# SPIDER OSINT Workstation — Knowledge & Architecture Index (L1)

## L2 — Vận hành, Cấu hình & Workflow (Nạp theo nhu cầu)
- **Tool Registry (Single Source of Truth):** `config/tool_registry.json` (`config/tool_registry.schema.json`), đồng bộ với `config/capabilities.yaml`.
- **Chính sách Workstation:** `config/workstation_policy.yaml` và `config/policies.yaml`.
- **Agent Skills (`skills/<skill-name>/SKILL.md`):** 17 kỹ năng chuẩn `agentskills.io` (`investigation-planning`, `tool-selection`, `advanced-search`, `source-verification`, `ai-fact-checking`, `document-analysis`, `image-video-verification`, `landscape-geolocation`, `chronolocation`, `historical-research`, `web-archives`, `vietnam-public-data`, `corporate-research`, `authorized-cyber-research`, `evidence-preservation`, `investigation-reporting`, `osint-tutor`).
- **Workflow Library (`workflows/*.yaml`):** 14 quy trình điều tra & kiểm chứng có approval gate, budget và stop condition (`workflows/workflow.schema.json`).
- **Giáo trình cốt lõi (23 chuyên đề):** `academy/METHODOLOGY_CORE.md`
- **Dữ liệu & Pháp luật Việt Nam:** `academy/VIETNAM_PUBLIC_DATA_AND_LAW.md`
- **Lộ trình 60 giờ & 60 câu hỏi ôn tập:** `academy/curriculum_60h.json`
- **Mẫu hồ sơ vụ án (Case Templates):** `academy/templates/`

## L3 — Kiến trúc SPIDER Engine & Tài liệu chuyên sâu
- **Dashboard Offline:** `workstation/dashboard/index.html` (mở qua shortcut Desktop `SPIDER OSINT Workstation.lnk`).
- **Extension & Tab Groups:** `workstation/config/extensions_manifest.json`, `workstation/config/saved_tab_groups.json`.
- **MCP & Automation Contracts:** `docs/MCP.md`, `workstation/config/mcp_servers.sample.json`, `src/spider/service/service.py`.
- **Software Later Roadmap:** `workstation/docs/SOFTWARE_LATER_ROADMAP.md`.
- **Kiến trúc & Audit SPIDER:** `docs/MASTER_INVESTIGATION_ENGINE_PLAN_VI.md`, `docs/ARCHITECTURE.md`, `docs/CLEANUP_REPORT.md`.
