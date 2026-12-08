---
name: advanced-search
description: "Thiết kế và kiểm chứng truy vấn tìm kiếm nâng cao đa máy tìm kiếm và kho học thuật mở."
metadata:
  version: "1.0.0"
  standard: "agentskills.io"
  tool_ids: ["google_advanced_search", "bing_search", "duckduckgo_search", "openalex", "crossref_search"]
---

# advanced-search

## Trigger
Khi tìm tài liệu PDF công khai, văn bản, công bố khoa học hoặc mở rộng đầu mối.

## Inputs / Outputs
Input: Từ khóa, domain, filetype, DOI | Output: Danh sách URL nguồn gốc đã lọc trùng

## Procedure
1. Dùng toán tử chính xác (site:, filetype:, cụm từ).
2. Đối chiếu chéo tối thiểu 2 máy tìm kiếm (Google + Bing/DuckDuckGo).
3. Mở trực tiếp URL gốc; loại bỏ query echo và trang tổng hợp không rõ nguồn.

## Tool IDs
- `google_advanced_search`
- `bing_search`
- `duckduckgo_search`
- `openalex`
- `crossref_search`

## Policy & Safety
Không tìm kiếm hoặc lập chỉ mục dữ liệu rò rỉ/breach.

## Limitations
Kết quả tìm kiếm chỉ là SEARCH_LEAD, chưa phải bằng chứng xác nhận.

## Validation & Fallback
- **Validation:** Mỗi URL giữ lại phải mở được và chứa đúng nội dung trích dẫn.
- **Fallback:** Chuyển sang archive_recovery nếu URL gốc trả 404.
