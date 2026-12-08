import asyncio
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
DASHBOARD_URL = (ROOT / "workstation" / "dashboard" / "index.html").as_uri()


def test_offline_dashboard_functionality(tmp_path):
    previous_policy = asyncio.get_event_loop_policy()
    if hasattr(asyncio, "WindowsProactorEventLoopPolicy"):
        asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            context = browser.new_context()
            page = context.new_page()

            errors = []
            ext_reqs = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
            page.on("request", lambda r: ext_reqs.append(r.url) if not r.url.startswith("file://") else None)

            page.goto(DASHBOARD_URL, wait_until="load")

            # 1. Search and filters
            page.click('button[data-tab="catalog"]')
            page.fill("#flt-q", "vbpl")
            assert "1 /" in page.locator("#catalog-count").inner_text()

            # 2. Tool Selector
            page.click('button[data-tab="selector"]')
            page.select_option("#goal-select", "vietnam_legal")
            assert "vbpl.vn" in page.locator("#goal-output").inner_text()

            # 3. Academy Quiz & localStorage progress
            page.click('button[data-tab="academy"]')
            page.locator("#tab-academy details summary").first.click()
            page.locator('input[name="M01_q0"][value="0"]').check()
            page.locator('button[data-mid="M01"]').click()
            assert "Đúng" in page.locator("#fb_M01_0").inner_text()

            # 4. Progress tab JSON preview
            page.click('button[data-tab="progress"]')
            preview = json.loads(page.locator("#progress-json-preview").inner_text())
            assert preview["quiz_scores"]["M01"] == 1

            # 5. Skills & Workflows tab
            page.click('button[data-tab="skills"]')
            assert "Agent Skills (17)" in page.locator("#tab-skills").inner_text()
            assert "Workflow Library (14)" in page.locator("#tab-skills").inner_text()

            # 6. Theme toggle
            page.click("#btn-theme")
            assert page.evaluate("document.body.classList.contains('light-mode')")

            assert errors == []
            assert ext_reqs == []
            browser.close()
    finally:
        asyncio.set_event_loop_policy(previous_policy)
