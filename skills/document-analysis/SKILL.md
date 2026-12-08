---
name: document-analysis
description: "Phân tích tài liệu công khai (PDF, báo cáo, công báo, dữ liệu bảng) và chuẩn hóa cấu trúc bằng script."
metadata:
  version: "1.0.0"
  standard: "agentskills.io"
  tool_ids: ["vn_vbpl", "vn_cong_bao", "notebooklm", "google_scholar", "core_ac_uk"]
---

# document-analysis

## Trigger
Khi cần trích xuất dữ kiện, ngày ban hành và đối chiếu nhiều văn bản công khai.

## Inputs / Outputs
Input: PDF/HTML/CSV công khai | Output: Tóm tắt có trích dẫn đoạn + SHA-256 tệp gốc

## Procedure
1. Lưu tệp gốc và tính SHA-256 trước khi xử lý.
2. Dùng script Python cho parsing/deduplication; chỉ dùng AI cho tổng hợp ngữ nghĩa.
3. Kiểm tra ngày hiệu lực và văn bản sửa đổi trên vbpl.vn hoặc Crossref.

## Tool IDs
- `vn_vbpl`
- `vn_cong_bao`
- `notebooklm`
- `google_scholar`
- `core_ac_uk`

## Policy & Safety
Chỉ xử lý tài liệu công khai hợp pháp; không vượt paywall.

## Limitations
PDF scan không có lớp text cần OCR (giai đoạn Software Later) hoặc đọc thủ công.

## Validation & Fallback
- **Validation:** Mỗi số liệu trích ra phải ghi kèm số trang/điều khoản.
- **Fallback:** Gắn nhãn PARTIAL nếu tài liệu bị thiếu trang hoặc không đọc được.
