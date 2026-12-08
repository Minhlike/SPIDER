"""Single-Source-of-Truth generator for SPIDER OSINT Workstation.

Reads `config/tool_registry.json`, validates it against `config/tool_registry.schema.json`
and `config/capabilities.yaml`, then deterministically generates:
  - workstation/bookmarks/spider_osint_bookmarks.html
  - workstation/dashboard/data/catalog.js
  - workstation/config/saved_tab_groups.json
  - workstation/docs/TOOL_CATALOG_SUMMARY.md
And optionally updates Chrome's `Default/Bookmarks` JSON when `--sync-chrome-bookmarks` is passed
(only when Chrome is not running on the human profile).
"""
import argparse
import hashlib
import html
import json
import sys
from collections import defaultdict
from pathlib import Path

import jsonschema
import yaml

ROOT = Path(__file__).resolve().parents[2]
REGISTRY_PATH = ROOT / "config" / "tool_registry.json"
SCHEMA_PATH = ROOT / "config" / "tool_registry.schema.json"
CAPABILITIES_PATH = ROOT / "config" / "capabilities.yaml"
WORKSTATION_POLICY_PATH = ROOT / "config" / "workstation_policy.yaml"
EXTENSIONS_PATH = ROOT / "workstation" / "config" / "extensions_manifest.json"
SOFTWARE_ROADMAP_PATH = ROOT / "workstation" / "config" / "software_roadmap.json"

BOOKMARKS_HTML_OUT = ROOT / "workstation" / "bookmarks" / "spider_osint_bookmarks.html"
CATALOG_JS_OUT = ROOT / "workstation" / "dashboard" / "data" / "catalog.js"
TAB_GROUPS_OUT = ROOT / "workstation" / "config" / "saved_tab_groups.json"
SUMMARY_MD_OUT = ROOT / "workstation" / "docs" / "TOOL_CATALOG_SUMMARY.md"
ACADEMY_JS_OUT = ROOT / "workstation" / "dashboard" / "data" / "academy.js"
CURRICULUM_PATH = ROOT / "academy" / "curriculum_60h.json"
TEMPLATES_DIR = ROOT / "academy" / "templates"
SKILLS_DIR = ROOT / "skills"
WORKFLOWS_DIR = ROOT / "workflows"

DEFAULT_CHROME_BOOKMARKS = Path(r"D:\SPIDER_LOCAL\browser\human\Default\Bookmarks")

CATEGORY_LABELS_VI = {
    "VIETNAM_OSINT": "01. Vietnam OSINT (Ưu tiên cao)",
    "ACADEMY": "02. Academy & Giáo trình",
    "AI_RESEARCH": "03. AI Research & Grounding",
    "ADVANCED_SEARCH": "04. Tìm kiếm nâng cao & Học thuật",
    "IMAGE_FORENSICS": "05. Pháp chứng Hình ảnh",
    "VIDEO_AUDIO": "06. Xác minh Video & Âm thanh",
    "GEOINT": "07. GEOINT & Bản đồ",
    "SATELLITE_TIME": "08. Vệ tinh & Chronolocation",
    "WEB_ARCHIVES": "09. Lưu trữ Web (Archives)",
    "PUBLIC_INFO_VERIFICATION": "10. Kiểm chứng thông tin công khai",
    "PASSIVE_CYBER_OSINT": "11. Passive Cyber OSINT & SPIDER Core",
    "CORPORATE_ECONOMIC": "12. Dữ liệu Doanh nghiệp & Kinh tế",
    "TRANSPORT": "13. Hàng không & Hàng hải công khai",
    "DATA_ANALYSIS": "14. Phân tích & Trực quan hóa dữ liệu",
    "EVIDENCE_REPORTING": "15. Bảo toàn Chứng cứ & Báo cáo",
    "PRACTICE": "16. Thực hành (Bellingcat / Lab)",
    "UPDATES": "17. Nguồn cập nhật OSINT & AI",
}

TAB_GROUP_ORDER = [
    ("START", "START — Khởi động & Quy chuẩn", "blue"),
    ("ACADEMY", "ACADEMY — Giáo trình & Tư duy", "cyan"),
    ("AI", "AI — Nghiên cứu cùng AI có kiểm chứng", "purple"),
    ("SEARCH", "SEARCH — Tìm kiếm nâng cao & Học thuật", "green"),
    ("VIETNAM", "VIETNAM — Dữ liệu công khai Việt Nam", "red"),
    ("IMAGE/VIDEO", "IMAGE/VIDEO — Pháp chứng ảnh & video", "yellow"),
    ("GEOINT", "GEOINT — Định vị địa lý & Vận tải", "orange"),
    ("SATELLITE/TIME", "SATELLITE/TIME — Vệ tinh & Thời gian", "pink"),
    ("ARCHIVES", "ARCHIVES — Kho lưu trữ Web", "grey"),
    ("CYBER", "CYBER — Hạ tầng mạng thụ động", "blue"),
    ("DATA", "DATA — Phân tích & Doanh nghiệp", "cyan"),
    ("EVIDENCE", "EVIDENCE — Chứng cứ & Báo cáo", "green"),
    ("PRACTICE", "PRACTICE — Thực hành OSINT", "purple"),
]

# Core curated 4-8 URLs per Saved Tab Group (referencing tool IDs in tool_registry.json)
TAB_GROUP_CORE_IDS = {
    "START": [
        "spider_workstation_dashboard",
        "spider_local_web_ui",
        "week_in_osint",
        "agent_skills_spec",
        "mcp_spec",
    ],
    "ACADEMY": [
        "bellingcat_resources",
        "bellingcat_toolkit",
        "gijn_resource_center",
        "digital_digging",
        "exposing_invisible_kit",
        "verification_handbook",
    ],
    "AI": [
        "chatgpt_web",
        "gemini_web",
        "notebooklm",
        "claude_web",
        "perplexity_ai",
        "deepl_translate",
    ],
    "SEARCH": [
        "google_advanced_search",
        "bing_search",
        "duckduckgo_search",
        "google_scholar",
        "openalex",
        "crossref_search",
    ],
    "VIETNAM": [
        "vn_dang_ky_kinh_doanh",
        "vn_mua_sam_cong",
        "vn_cuc_thong_ke",
        "vn_vbpl",
        "vn_cong_bao",
        "vn_vnnic",
        "vn_hose",
        "vn_chinh_phu",
    ],
    "IMAGE/VIDEO": [
        "google_lens",
        "tineye",
        "yandex_images",
        "forensically",
        "c2pa_verify",
        "invid_weverify",
        "google_fact_check_explorer",
    ],
    "GEOINT": [
        "google_maps",
        "google_earth_web",
        "openstreetmap",
        "overpass_turbo",
        "bellingcat_osm_search",
        "mapillary",
        "flightradar24",
    ],
    "SATELLITE/TIME": [
        "copernicus_browser",
        "nasa_worldview",
        "nasa_firms",
        "suncalc",
        "shademap",
        "timeanddate",
    ],
    "ARCHIVES": [
        "wayback_machine",
        "arquivo_pt",
        "archive_today",
        "archiveweb_page",
        "replayweb_page",
        "common_crawl",
    ],
    "CYBER": [
        "icann_lookup",
        "rdap_org",
        "google_dig",
        "crt_sh",
        "ripestat",
        "apnic_whois",
        "bgp_tools",
        "urlscan_io",
    ],
    "DATA": [
        "opencorporates",
        "sec_edgar",
        "world_bank_data",
        "datawrapper",
        "rawgraphs",
        "regex101",
        "cyberchef",
    ],
    "EVIDENCE": [
        "spider_evidence_store",
        "berkeley_protocol",
        "singlefile_ext",
        "archiveweb_page",
        "replayweb_page",
        "zotero_org",
    ],
    "PRACTICE": [
        "bellingcat_challenge",
        "sofia_santos_osint",
        "osint_dojo",
        "geohints",
        "openguessr",
        "cyberdefenders",
    ],
}


def load_and_validate() -> tuple[dict, dict, dict]:
    registry = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    jsonschema.validate(instance=registry, schema=schema)

    capabilities = yaml.safe_load(CAPABILITIES_PATH.read_text(encoding="utf-8")) or {}
    cap_names = set((capabilities.get("capabilities") or {}).keys())

    tools = registry["tools"]
    seen_ids: set[str] = set()
    for tool in tools:
        tid = tool["id"]
        if tid in seen_ids:
            raise ValueError(f"Duplicate tool ID: {tid}")
        seen_ids.add(tid)

    for tool in tools:
        for fid in tool["fallback_ids"]:
            if fid not in seen_ids:
                raise ValueError(f"Tool {tool['id']} references unknown fallback_id '{fid}'")
        scid = tool.get("spider_capability_id")
        if scid and scid not in cap_names:
            raise ValueError(f"Tool {tool['id']} references unknown spider_capability_id '{scid}'")

    return registry, capabilities, {t["id"]: t for t in tools}


def build_saved_tab_groups(by_id: dict[str, dict]) -> dict:
    groups = []
    for gid, title, color in TAB_GROUP_ORDER:
        tool_ids = TAB_GROUP_CORE_IDS[gid]
        tabs = []
        for tid in tool_ids:
            tool = by_id[tid]
            if not tool.get("url"):
                continue
            tabs.append({
                "id": tid,
                "title": tool["name"],
                "url": tool["url"],
                "category": tool["category"],
            })
        if not (4 <= len(tabs) <= 8):
            raise ValueError(f"Tab group {gid} has {len(tabs)} tabs; expected 4..8")
        groups.append({
            "id": gid,
            "title": title,
            "color": color,
            "tabs": tabs,
        })
    return {
        "version": "1.0.0",
        "updated_at": "2026-12-08",
        "startup_tabs": [
            {
                "id": "spider_workstation_dashboard",
                "title": "SPIDER OSINT Workstation Dashboard",
                "url": "file:///D:/PhanMem_Tools/SPIDER/workstation/dashboard/index.html",
            }
        ],
        "groups": groups,
    }


def generate_bookmarks_html(tools: list[dict], tab_groups: dict) -> str:
    by_cat: dict[str, list[dict]] = defaultdict(list)
    for tool in tools:
        if tool.get("url"):
            by_cat[tool["category"]].append(tool)

    lines = [
        "<!DOCTYPE NETSCAPE-Bookmark-file-1>",
        '<META HTTP-EQUIV="Content-Type" CONTENT="text/html; charset=UTF-8">',
        "<TITLE>SPIDER OSINT Workstation Bookmarks</TITLE>",
        "<H1>SPIDER OSINT Workstation Bookmarks</H1>",
        "<DL><p>",
        '    <DT><H3 PERSONAL_TOOLBAR_FOLDER="true">SPIDER OSINT Workstation</H3>',
        "    <DL><p>",
        '        <DT><A HREF="file:///D:/PhanMem_Tools/SPIDER/workstation/dashboard/index.html">SPIDER Workstation Dashboard</A>',
        '        <DT><A HREF="http://127.0.0.1:8876/">SPIDER Engine Local Web UI</A>',
        "        <DT><H3>Tab Groups (Mở theo nhóm 4-8 tab)</H3>",
        "        <DL><p>",
    ]
    for grp in tab_groups["groups"]:
        lines.append(f'            <DT><H3>{html.escape(grp["title"])}</H3>')
        lines.append("            <DL><p>")
        for tab in grp["tabs"]:
            lines.append(f'                <DT><A HREF="{html.escape(tab["url"])}">{html.escape(tab["title"])}</A>')
        lines.append("            </DL><p>")
    lines.append("        </DL><p>")

    for cat_key, label in CATEGORY_LABELS_VI.items():
        items = by_cat.get(cat_key, [])
        if not items:
            continue
        lines.append(f"        <DT><H3>{html.escape(label)}</H3>")
        lines.append("        <DL><p>")
        for item in items:
            lines.append(f'            <DT><A HREF="{html.escape(item["url"])}">{html.escape(item["name"])}</A>')
        lines.append("        </DL><p>")

    lines.extend([
        "    </DL><p>",
        "</DL><p>",
    ])
    return "\n".join(lines) + "\n"


def _chrome_bookmark_checksum(roots: dict) -> str:
    # Standard Chromium Bookmarks MD5 checksum (useful for integrity verification)
    md5 = hashlib.md5()

    def walk(node: dict) -> None:
        node_type = node.get("type")
        if node_type == "url":
            md5.update(str(node.get("id", "")).encode("utf-8"))
            md5.update(str(node.get("name", "")).encode("utf-16-le"))
            md5.update(b"url")
            md5.update(str(node.get("url", "")).encode("utf-8"))
        elif node_type == "folder":
            md5.update(str(node.get("id", "")).encode("utf-8"))
            md5.update(str(node.get("name", "")).encode("utf-16-le"))
            md5.update(b"folder")
            for child in node.get("children", []):
                walk(child)

    for key in ("bookmark_bar", "other", "synced"):
        if key in roots:
            walk(roots[key])
    return md5.hexdigest()


def write_chrome_bookmarks_json(tools: list[dict], tab_groups: dict, target_path: Path) -> int:
    by_cat: dict[str, list[dict]] = defaultdict(list)
    for tool in tools:
        if tool.get("url"):
            by_cat[tool["category"]].append(tool)

    next_id = 1

    def new_id() -> str:
        nonlocal next_id
        val = str(next_id)
        next_id += 1
        return val

    def make_url(name: str, url: str) -> dict:
        return {
            "date_added": "13441193000000000",
            "date_last_used": "0",
            "id": new_id(),
            "name": name,
            "type": "url",
            "url": url,
        }

    def make_folder(name: str, children: list[dict]) -> dict:
        return {
            "children": children,
            "date_added": "13441193000000000",
            "date_last_used": "0",
            "date_modified": "13441193000000000",
            "id": new_id(),
            "name": name,
            "type": "folder",
        }

    bar_children = [
        make_url("SPIDER Dashboard", "file:///D:/PhanMem_Tools/SPIDER/workstation/dashboard/index.html"),
        make_url("SPIDER Engine", "http://127.0.0.1:8876/"),
    ]

    # Put Vietnam OSINT & Tab Groups directly accessible on Bookmark Bar
    tab_group_folders = []
    for grp in tab_groups["groups"]:
        tab_group_folders.append(
            make_folder(grp["id"], [make_url(t["title"], t["url"]) for t in grp["tabs"]])
        )
    bar_children.append(make_folder("Tab Groups", tab_group_folders))

    vn_items = by_cat.get("VIETNAM_OSINT", [])
    if vn_items:
        bar_children.append(make_folder("Vietnam OSINT", [make_url(i["name"], i["url"]) for i in vn_items]))

    # Remaining categories inside "OSINT Catalog" folder on Bookmark Bar
    catalog_folders = []
    for cat_key, label in CATEGORY_LABELS_VI.items():
        if cat_key == "VIETNAM_OSINT":
            continue
        items = by_cat.get(cat_key, [])
        if items:
            catalog_folders.append(make_folder(label, [make_url(i["name"], i["url"]) for i in items]))
    bar_children.append(make_folder("OSINT Catalog", catalog_folders))

    roots = {
        "bookmark_bar": make_folder("Bookmarks bar", bar_children),
        "other": make_folder("Other bookmarks", []),
        "synced": make_folder("Mobile bookmarks", []),
    }
    doc = {
        "checksum": _chrome_bookmark_checksum(roots),
        "roots": roots,
        "version": 1,
    }
    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(json.dumps(doc, indent=3, ensure_ascii=False), encoding="utf-8")

    # Count total URL bookmarks (excluding duplicate tab-group shortcuts vs unique catalog)
    def count_urls(node: dict) -> int:
        if node.get("type") == "url":
            return 1
        return sum(count_urls(c) for c in node.get("children", []))

    return count_urls(roots["bookmark_bar"])


def generate_catalog_js(registry: dict, capabilities: dict, tab_groups: dict) -> str:
    extensions = json.loads(EXTENSIONS_PATH.read_text(encoding="utf-8")) if EXTENSIONS_PATH.exists() else {"extensions": []}
    software = json.loads(SOFTWARE_ROADMAP_PATH.read_text(encoding="utf-8")) if SOFTWARE_ROADMAP_PATH.exists() else {"categories": []}
    policy = yaml.safe_load(WORKSTATION_POLICY_PATH.read_text(encoding="utf-8")) if WORKSTATION_POLICY_PATH.exists() else {}

    bundle = {
        "catalog": registry,
        "capabilities": capabilities,
        "tab_groups": tab_groups,
        "extensions": extensions,
        "software_roadmap": software,
        "workstation_policy": policy,
    }
    return "// Auto-generated by workstation/scripts/build_registry_assets.py — DO NOT EDIT MANUALLY\nwindow.SPIDER_WORKSTATION_DATA = " + json.dumps(bundle, ensure_ascii=False) + ";\n"


def generate_summary_md(registry: dict, tab_groups: dict) -> str:
    tools = registry["tools"]
    by_cat = defaultdict(int)
    by_method = defaultdict(int)
    by_status = defaultdict(int)
    by_verify = defaultdict(int)
    vn_count = 0
    for t in tools:
        by_cat[t["category"]] += 1
        by_method[t["automation_method"]] += 1
        by_status[t["integration_status"]] += 1
        by_verify[t["verification_status"]] += 1
        if t.get("vietnam_priority"):
            vn_count += 1

    lines = [
        "# Báo cáo Tool Registry — SPIDER OSINT Workstation",
        "",
        f"- **Phiên bản catalog:** `{registry['version']}`",
        f"- **Cập nhật lần cuối:** `{registry['updated_at']}`",
        f"- **Tổng số tài nguyên chất lượng:** **{len(tools)}** (Ưu tiên Việt Nam: **{vn_count}**)",
        f"- **Số nhóm tab (Saved Tab Groups):** **{len(tab_groups['groups'])}**",
        "",
        "## Phân bổ theo danh mục",
        "",
        "| Danh mục | Số lượng |",
        "|---|---:|",
    ]
    for k, label in CATEGORY_LABELS_VI.items():
        lines.append(f"| {label} | {by_cat.get(k, 0)} |")
    lines.extend([
        "",
        "## Phân bổ theo Automation Method & Integration Status",
        "",
        f"- **Automation method:** " + ", ".join(f"`{k}`: {v}" for k, v in sorted(by_method.items())),
        f"- **Integration status:** " + ", ".join(f"`{k}`: {v}" for k, v in sorted(by_status.items())),
        f"- **Verification status:** " + ", ".join(f"`{k}`: {v}" for k, v in sorted(by_verify.items())),
    ])
    return "\n".join(lines) + "\n"


def generate_academy_js() -> str:
    curriculum = json.loads(CURRICULUM_PATH.read_text(encoding="utf-8")) if CURRICULUM_PATH.exists() else {"modules": []}
    templates = []
    if TEMPLATES_DIR.exists():
        for path in sorted(TEMPLATES_DIR.iterdir()):
            if path.is_file():
                templates.append({"name": path.name, "content": path.read_text(encoding="utf-8")})

    skills = []
    if SKILLS_DIR.exists():
        for skill_md in sorted(SKILLS_DIR.glob("*/SKILL.md")):
            text = skill_md.read_text(encoding="utf-8")
            meta = {"id": skill_md.parent.name, "name": skill_md.parent.name, "description": "", "body": text}
            if text.startswith("---"):
                parts = text.split("---", 2)
                if len(parts) >= 3:
                    front = yaml.safe_load(parts[1]) or {}
                    meta["name"] = front.get("name", meta["id"])
                    meta["description"] = front.get("description", "")
                    meta["tool_ids"] = front.get("metadata", {}).get("tool_ids", []) if isinstance(front.get("metadata"), dict) else []
            skills.append(meta)

    workflows = []
    if WORKFLOWS_DIR.exists():
        for wf_file in sorted(WORKFLOWS_DIR.glob("*.yaml")):
            data = yaml.safe_load(wf_file.read_text(encoding="utf-8")) or {}
            if "id" in data:
                workflows.append(data)

    bundle = {
        "curriculum": curriculum,
        "templates": templates,
        "skills": skills,
        "workflows": workflows,
    }
    return "// Auto-generated by workstation/scripts/build_registry_assets.py — DO NOT EDIT MANUALLY\nwindow.SPIDER_ACADEMY_DATA = " + json.dumps(bundle, ensure_ascii=False) + ";\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Build SPIDER OSINT Workstation assets from Tool Registry")
    parser.add_argument("--sync-chrome-bookmarks", action="store_true", help="Write Chrome Bookmarks JSON to D:\\SPIDER_LOCAL\\browser\\human\\Default\\Bookmarks")
    parser.add_argument("--chrome-bookmarks-path", type=Path, default=DEFAULT_CHROME_BOOKMARKS)
    args = parser.parse_args()

    registry, capabilities, by_id = load_and_validate()
    tab_groups = build_saved_tab_groups(by_id)

    BOOKMARKS_HTML_OUT.parent.mkdir(parents=True, exist_ok=True)
    CATALOG_JS_OUT.parent.mkdir(parents=True, exist_ok=True)
    TAB_GROUPS_OUT.parent.mkdir(parents=True, exist_ok=True)
    SUMMARY_MD_OUT.parent.mkdir(parents=True, exist_ok=True)

    BOOKMARKS_HTML_OUT.write_text(generate_bookmarks_html(registry["tools"], tab_groups), encoding="utf-8")
    TAB_GROUPS_OUT.write_text(json.dumps(tab_groups, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    CATALOG_JS_OUT.write_text(generate_catalog_js(registry, capabilities, tab_groups), encoding="utf-8")
    ACADEMY_JS_OUT.write_text(generate_academy_js(), encoding="utf-8")
    SUMMARY_MD_OUT.write_text(generate_summary_md(registry, tab_groups), encoding="utf-8")

    print(f"Validated {len(registry['tools'])} tools against schema and capabilities.yaml.")
    print(f"Generated: {BOOKMARKS_HTML_OUT.relative_to(ROOT)}")
    print(f"Generated: {TAB_GROUPS_OUT.relative_to(ROOT)}")
    print(f"Generated: {CATALOG_JS_OUT.relative_to(ROOT)}")
    print(f"Generated: {ACADEMY_JS_OUT.relative_to(ROOT)}")
    print(f"Generated: {SUMMARY_MD_OUT.relative_to(ROOT)}")

    if args.sync_chrome_bookmarks:
        total_bm = write_chrome_bookmarks_json(registry["tools"], tab_groups, args.chrome_bookmarks_path)
        print(f"Synced {total_bm} Chrome bookmark entries to {args.chrome_bookmarks_path}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
