---
name: image-video-verification
description: "Xác minh nguồn gốc ảnh/video bằng tìm kiếm ngược đa công cụ, tách keyframe, metadata và C2PA."
metadata:
  version: "1.0.0"
  standard: "agentskills.io"
  tool_ids: ["google_lens", "tineye", "yandex_images", "forensically", "c2pa_verify", "invid_weverify"]
---

# image-video-verification

## Trigger
Khi xác minh tính xác thực, bối cảnh thời gian hoặc dấu hiệu chỉnh sửa của ảnh/video.

## Inputs / Outputs
Input: Ảnh/Video công khai | Output: Ngày xuất hiện sớm nhất, C2PA manifest, keyframes, kết luận độ tin cậy

## Procedure
1. Tách keyframe nếu là video (InVID-WeVerify).
2. Tìm kiếm ngược trên TinEye, Google Lens, Yandex để tìm bản gốc sớm nhất.
3. Kiểm tra C2PA Content Credentials và phân tích cục bộ trên Forensically (không upload ảnh nhạy cảm).

## Tool IDs
- `google_lens`
- `tineye`
- `yandex_images`
- `forensically`
- `c2pa_verify`
- `invid_weverify`

## Policy & Safety
Phê duyệt bắt buộc (approval_required) trước khi tải ảnh lên công cụ bên ngoài.

## Limitations
Thiếu EXIF hoặc không có C2PA không chứng minh ảnh giả; ELA chỉ mang tính hỗ trợ.

## Validation & Fallback
- **Validation:** Đối chiếu cảnh quan nền trước khi kết luận bối cảnh.
- **Fallback:** Nếu tất cả công cụ ngược không có kết quả -> giữ UNKNOWN.
