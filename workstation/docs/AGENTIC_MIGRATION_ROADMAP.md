# Lộ trình Chuyển đổi Agentic OSINT & Tối ưu Chi phí (Phase G)

## 1. Kiến trúc tổng thể (Single Main Agent, Deterministic Core)
```text
User → Main Agent Orchestrator → Workflow/Skill Router → Policy Gate (Deny-by-Default)
     → Automation Adapter Priority (1. API → 2. Local Script → 3. Trusted MCP → 4. Agent Browser → 5. Human Fallback)
     → Immutable Evidence Store (SQLite WAL + SHA-256) → Verifier (ACH / Hallucination Audit) → Report
```

- **Giữ SPIDER core deterministic:** `SpiderEngine` và `SpiderService` không phụ thuộc LLM.
- **Một Agent chính:** Các vai trò Researcher → Analyst → Verifier → Reporter chạy tuần tự trong một Agent chính, không xây multi-agent framework mới.

## 2. Thứ tự ưu tiên Automation & Tài liệu chuẩn đã đối chiếu
1. **Official API / Structured Public Data** (OpenAlex, Crossref, RDAP, Copernicus, NVD, CISA KEV).
2. **Deterministic Local Scripts** (Python hashing SHA-256, CSV/JSON parsing, deduplication, schema validation).
3. **Trusted MCP** (`spider.mcp.stdio` theo chuẩn `modelcontextprotocol.io`).
4. **Browser Automation (Isolated Profile)** (`@playwright/mcp` trỏ `D:\SPIDER_LOCAL\browser\agent`, ưu tiên accessibility snapshots; không dùng profile Human).
5. **Human-Only Fallback** (CAPTCHA, VNeID, đăng nhập, thanh toán, xác minh trực quan cuối cùng).

## 3. Chính sách Tối ưu Chi phí
- Script xử lý 100% hashing, parsing, deduplication, validation.
- AI chỉ xử lý suy luận, phân loại, tổng hợp có trích dẫn.
- Cache nguồn thu thập dưới `D:\SPIDER_LOCAL\cache`.
- Chỉ nạp L1 (`AGENTS.md` + `INDEX.md`) khi khởi tạo; nạp L2/L3 theo từng skill/workflow cần thiết.
- Model nhanh cho trích xuất/phân loại; model mạnh chỉ cho lập kế hoạch phức tạp và kiểm chứng mâu thuẫn.
- Giới hạn retry tối đa `2`, ngân sách trả phí mặc định `0`.
