---
name: web-archives
description: "Khôi phục và đối chiếu trang web đã bị xóa hoặc chỉnh sửa qua nhiều kho lưu trữ độc lập."
metadata:
  version: "1.0.0"
  standard: "agentskills.io"
  tool_ids: ["wayback_machine", "wayback_cdx_api", "arquivo_pt", "archive_today", "common_crawl", "archiveweb_page", "replayweb_page"]
---

# web-archives

## Trigger
Khi URL mục tiêu trả 404/đã sửa nội dung hoặc cần bảo quản bản chụp tương tác.

## Inputs / Outputs
Input: URL hoặc domain công khai | Output: Danh sách snapshot theo thời gian + gói WACZ/HTML cục bộ

## Procedure
1. Tra cứu Wayback Machine và CDX API; kiểm tra bổ sung Arquivo.pt, Archive.today, Common Crawl.
2. So sánh diff giữa các mốc snapshot để phát hiện sửa đổi âm thầm.
3. Dùng ArchiveWeb.page/SingleFile lưu bản đang mở về D:\SPIDER_LOCAL\evidence và băm SHA-256.

## Tool IDs
- `wayback_machine`
- `wayback_cdx_api`
- `arquivo_pt`
- `archive_today`
- `common_crawl`
- `archiveweb_page`
- `replayweb_page`

## Policy & Safety
Không dùng Save Page Now cho URL riêng tư/chứa token; không vượt paywall.

## Limitations
Không có bản lưu ở Wayback chỉ là NO_ARCHIVED_OBSERVATION, không phải trang chưa từng tồn tại.

## Validation & Fallback
- **Validation:** Lưu URL snapshot cụ thể kèm timestamp chuẩn ISO.
- **Fallback:** Chuyển sang tìm cache trên Google/Bing hoặc báo chí trích dẫn lại nếu mọi kho lưu trữ đều trống.
