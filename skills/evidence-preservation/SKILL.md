---
name: evidence-preservation
description: "Thu thập, băm SHA-256 và bảo toàn chuỗi lưu giữ vật chứng số theo Berkeley Protocol & SPIDER."
metadata:
  version: "1.0.0"
  standard: "agentskills.io"
  tool_ids: ["spider_evidence_store", "singlefile_ext", "archiveweb_page", "replayweb_page", "cyberchef", "berkeley_protocol"]
---

# evidence-preservation

## Trigger
Khi cần đóng băng một trang web, tài liệu hoặc đầu ra công cụ làm bằng chứng điều tra.

## Inputs / Outputs
Input: URL, file thô hoặc kết quả SPIDER | Output: Tệp bất biến trong D:\SPIDER_LOCAL\evidence + dòng evidence_matrix.csv

## Procedure
1. Thu thập bản gốc (SingleFile HTML / ArchiveWeb.page WACZ / SPIDER raw).
2. Tính SHA-256 ngay lập tức và lưu vào evidence_matrix.csv kèm observed_at_utc và tool_version.
3. Không bao giờ chỉnh sửa hay ghi đè file vật chứng gốc.

## Tool IDs
- `spider_evidence_store`
- `singlefile_ext`
- `archiveweb_page`
- `replayweb_page`
- `cyberchef`
- `berkeley_protocol`

## Policy & Safety
Vật chứng thực tế chỉ lưu dưới D:\SPIDER_LOCAL, không đưa vào Git.

## Limitations
Phải ghi nhận nếu trang chụp bị thiếu phần tử động hoặc có banner đăng nhập.

## Validation & Fallback
- **Validation:** Kiểm tra lại mã SHA-256 khớp 100% trước khi phát hành báo cáo.
- **Fallback:** Dùng ReplayWeb.page để kiểm chứng file WACZ có phát lại được ngoại tuyến không.
