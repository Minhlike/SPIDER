# Báo cáo Audit & Cleanup SPIDER — Milestone 1 (Phase A)

- **Ngày thực hiện:** 2026-12-08
- **Nhánh làm việc:** `codex/osint-workstation` (tạo từ `main` commit `bbcac7a`)
- **Môi trường local xác minh:** Windows 11 Home `10.0.26300`, RAM `15.71 GB`, CPU `12th Gen Intel(R) Core(TM) i5-12500H (16 logical)`, Python `3.12.8` (`runtime/venv`), Chrome đã cài tại `C:\Program Files\Google\Chrome\Application\chrome.exe`.
- **Phạm vi bảo toàn:** Không `reset --hard`, không `force push`, không `git clean -fdx`, không sửa `main`, không xóa các thành phần có test phụ thuộc nếu chưa chứng minh an toàn.

---

## 1. Baseline trước dọn dẹp

- **Tracked files ban đầu:** 307 tệp.
- **Kích thước thư mục local:** `runtime` (~1,975.93 MB, ignored), `data` (~1,078.94 MB, ignored), `tools` (~143.31 MB, trong đó **125.73 MB** file `.exe` và `.zip` bị Git track nhầm), `test-results` (~28.26 MB, ignored).
- **Baseline pytest (offline suite trước cleanup):**
  - `tests/unit`, `tests/contract`, `tests/integrity`, `tests/security`, `tests/resilience`: **391 passed** (74.90s)
  - `tests/integration`, `tests/ui`, `tests/e2e` (loại trừ `test_live_smoke.py` vì gọi Internet thực): **179 passed** (273.51s)
  - **Tổng offline baseline:** **570 passed, 0 failed, 0 skipped**.
- **`spider doctor --json`:** `HEALTHY`, SQLite WAL `true`, 13 providers đã đăng ký (`native_dns`, `native_rdap`, `native_ct`, `native_web`, `subfinder`, `metabigor`, `spiderfoot`, `maigret`, `github_public`, `gravatar_public`, `uncover`, `coccoc_browser`, `whatismyip`).

---

## 2. Phân loại thành phần (KEEP / REFACTOR / REMOVE / DEFER)

| Thành phần | Quyết định | Lý do & Bằng chứng | Ảnh hưởng |
|---|---|---|---|
| `src/spider/models/`, `core/`, `scheduler/`, `policy/`, `ingest/`, `storage/`, `resolution/`, `explain/`, `graph/`, `service/`, `mcp/`, `cli/`, `web/`, `launcher.py` | **KEEP** | Lõi deterministic, Pydantic v2, SQLite WAL + SingleDBWriter, SHA-256 immutable artifacts, DPAPI vault, MCP v2, UI/CLI và toàn bộ 570 offline tests phụ thuộc trực tiếp. | Giữ nguyên ổn định nền tảng. |
| `src/spider/capability/` & `config/capabilities.yaml`, `policies.yaml`, `investigation_questions.yaml`, `reasoning_rules.yaml`, `spider.yaml` | **KEEP** | Single Source of Truth cho capability và policy engine hiện tại; sẽ được mở rộng làm nền cho Tool Registry & Agentic OSINT. | Không phá vỡ tương thích ngược. |
| `src/spider/providers/native/` (`dns`, `rdap`, `ct`, `web`), `subfinder`, `metabigor`, `uncover`, `whatismyip`, `spiderfoot` | **KEEP** | Cung cấp zero-key infrastructure OSINT & threat/domain intelligence hợp pháp; `spiderfoot` cô lập GPL-2.0 qua subprocess. | Giữ nguyên adapter boundaries. |
| `src/spider/providers/fake/` | **KEEP** | Chỉ nạp khi `mode="test"` (`factory.py`); được dùng bởi 7 bộ test lõi (`budget_boundaries`, `evidence_workflow`, `investigation_actions`, `mcp_stdio`, `phase0_core`, `security`, `scheduler`). | Không nạp ở production. |
| `PERSONAL_FOOTPRINT`, `PUBLIC_PROFILE_LOOKUP`, `EMAIL_PUBLIC_PROFILE_LOOKUP`, `USERNAME_DISCOVERY`, `BROWSER_PERSONAL_DISCOVERY`, `maigret`, `coccoc_browser`, `github_public`, `gravatar_public`, `phone_page`, `discovery/vn_sources.py` | **REFACTOR / ISOLATE** | Lập hồ sơ cá nhân/email/username/theo dõi người thật nằm ngoài phạm vi Workstation mới. Tuy nhiên có ~100+ test hồi quy, contract, UI và E2E của SPIDER đang kiểm tra các module này. Vì vậy **không xóa vội** để giữ nguyên nền tảng và test suite, **cô lập khỏi workflow mặc định của Workstation** qua `config/workstation_policy.yaml`. | Giữ 100% test SPIDER xanh; Workstation mặc định chặn (deny-by-default) các capability lập hồ sơ cá nhân. |
| `tools/*/*.exe` và `tools/*/*.zip` (6 tệp nhị phân & nén) | **REMOVE FROM GIT INDEX** (`.exe` giữ local untracked, `.zip` xóa khỏi repo & đĩa) | `.gitignore` cũ chỉ ghi `tools/*.exe`, `tools/*.zip` nên bỏ sót thư mục con `tools/*/`. Đã gỡ khỏi Git index (`git rm --cached`) và cập nhật `.gitignore` dùng `tools/**/*.exe`, `tools/**/*.zip`. Giữ `subfinder.exe`, `metabigor.exe`, `uncover.exe` local để test hợp đồng/tích hợp vẫn chạy. | Giảm **125.73 MB** dung lượng Git tracked; xóa 3 file `.zip` trùng lặp (**43.70 MB** trên đĩa). |
| `audit_v1.py` | **REMOVE** | Script kiểm toán v1.0.0 cũ, hardcode đường dẫn, ghi `data/audit_test.db`, kiểm tra 3 file `.zip` đã bỏ; 0 tham chiếu từ `src/`, `tests/`, `docs/`. | Loại bỏ code chết ở root (8,397 bytes). |
| `start_spider.bat` | **REMOVE** | Wrapper 3 dòng dư thừa gọi `run_spider.bat`; 0 tham chiếu trong code/test (`run_spider.bat` + `stop_spider.bat` là entrypoint chuẩn). Đã cập nhật `README.md`. | Giảm trùng lặp launcher (62 bytes). |
| `pyproject.toml` (`pydantic-settings`, `alembic`) | **REMOVE (unused deps metadata)** | Quét AST toàn bộ `src/`, `tests/`, `benchmarks/`, `scripts/`: `pydantic_settings` (0 import) và `alembic` (0 import, không có `alembic.ini`, DB migrate qua `storage/migrations.py`). Không thay đổi `runtime/venv`. Ghi chú thêm: `fastapi`, `uvicorn`, `dnspython`, `aiosqlite`, `aiohttp` được import thực tế trong `src/spider` nhưng trước đây chưa khai báo tường minh trong `pyproject.toml` (giữ nguyên venv hiện tại theo kỷ luật không cài gói mới). | Làm sạch danh sách dependency khai báo sai. |
| `docs/AGENT_INVESTIGATION_INCREMENT_1..5.md`, `docs/V2_CORE_*`, `docs/PUBLIC_FOOTPRINT_REPORT_VI.md`, `memory/SESSION_LOGS/*`, `memory/HANDOFF_*` | **DEFER / ARCHIVE STATUS** | Đã được hợp nhất vào `docs/MASTER_INVESTIGATION_ENGINE_PLAN_VI.md`; giữ lại làm bằng chứng lịch sử kỹ thuật theo chính sách của Master Plan, không sử dụng làm backlog cạnh tranh. | Không mất lịch sử audit/ADR. |
| `.gitignore` | **REFACTOR / HARDEN** | Bổ sung `tools/**/*.exe`, `tools/**/*.zip`, `tools/**/*.tar.gz`, `tools/**/*_extracted/`, `SPIDER_LOCAL/`, `browser/`, `*.sqlite*`, `*.db*`, `*.cookie*`, `*.pem`, `*.key`; sửa rule `reports/` thành `reports/*` + whitelist chỉ cho `STATUS.json`, `CHECKPOINT.md`, `FINAL_REPORT.md` để không lộ report runtime cá nhân lên GitHub. | Bảo vệ repo public trước rò rỉ dữ liệu & profile. |

---

## 3. Chi tiết tệp đã xóa / gỡ khỏi Git & dung lượng giảm

| Tệp | Hành động | Dung lượng Git giảm (Bytes) | Dung lượng đĩa giảm (Bytes) |
|---|---|---:|---:|
| `tools/uncover/uncover.exe` | `git rm --cached` (giữ local ignored) | 30,922,752 | 0 |
| `tools/subfinder/subfinder.exe` | `git rm --cached` (giữ local ignored) | 30,048,256 | 0 |
| `tools/metabigor/metabigor_v2.2.0_windows_amd64.zip` | `git rm` (xóa khỏi Git & đĩa) | 25,050,116 | 25,050,116 |
| `tools/metabigor/metabigor.exe` | `git rm --cached` (giữ local ignored) | 25,035,264 | 0 |
| `tools/uncover/uncover_1.2.1_windows_amd64.zip` | `git rm` (xóa khỏi Git & đĩa) | 10,510,935 | 10,510,935 |
| `tools/subfinder/subfinder_2.16.0_windows_amd64.zip` | `git rm` (xóa khỏi Git & đĩa) | 10,264,416 | 10,264,416 |
| `audit_v1.py` | `git rm` (xóa khỏi Git & đĩa) | 8,397 | 8,397 |
| `start_spider.bat` | `git rm` (xóa khỏi Git & đĩa) | 62 | 62 |
| **Tổng cộng** | | **131,840,198 (~125.73 MB)** | **45,833,926 (~43.71 MB)** |

---

## 4. Kiểm chứng sau Cleanup

- Kiểm tra `git status` và danh sách file staged: không có `.env`, `.dpapi`, database, cookie, screenshot hay file nhị phân `.exe`/`.zip`.
- Đã chạy lại bộ test `tests/unit`, `tests/contract`, `tests/integrity`, `tests/security`, `tests/resilience` sau cleanup: **391 passed in 63.92s** (0 failed, 0 skipped).
