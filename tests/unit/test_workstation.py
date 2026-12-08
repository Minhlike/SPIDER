import json
import os
from pathlib import Path

import jsonschema
import pytest
import yaml

from spider.workstation.contracts import AdapterRequest, PolicyGate, sanitize_untrusted_text
from spider.workstation.evidence import (
    EvidenceImmutabilityError,
    init_case_workspace,
    record_evidence_artifact,
)
from spider.workstation.runner import dry_run_workflow, run_harmless_fixture_workflow

ROOT = Path(__file__).resolve().parents[2]


def test_tool_registry_schema_and_uniqueness():
    schema = json.loads((ROOT / "config" / "tool_registry.schema.json").read_text(encoding="utf-8"))
    registry = json.loads((ROOT / "config" / "tool_registry.json").read_text(encoding="utf-8"))
    jsonschema.validate(instance=registry, schema=schema)

    tools = registry["tools"]
    assert 120 <= len(tools) <= 200
    ids = [t["id"] for t in tools]
    assert len(ids) == len(set(ids))

    caps = yaml.safe_load((ROOT / "config" / "capabilities.yaml").read_text(encoding="utf-8"))["capabilities"]
    id_set = set(ids)
    for t in tools:
        for fid in t["fallback_ids"]:
            assert fid in id_set
        if t.get("spider_capability_id"):
            assert t["spider_capability_id"] in caps


def test_skills_and_workflows_valid_references():
    wf_files = sorted((ROOT / "workflows").glob("*.yaml"))
    assert len(wf_files) == 14
    for wf in wf_files:
        res = dry_run_workflow(wf, "example.invalid")
        assert res["status"] == "DRY_RUN_READY"
        assert res["retry_limit"] <= 2
        assert res["paid_budget_default"] == 0
        assert len(res["stop_conditions"]) >= 1

    skill_dirs = [p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")]
    assert len(skill_dirs) == 17


def test_saved_tab_groups_and_extensions_manifest():
    groups = json.loads((ROOT / "workstation" / "config" / "saved_tab_groups.json").read_text(encoding="utf-8"))["groups"]
    assert len(groups) == 13
    for grp in groups:
        assert 4 <= len(grp["tabs"]) <= 8

    exts = json.loads((ROOT / "workstation" / "config" / "extensions_manifest.json").read_text(encoding="utf-8"))["extensions"]
    assert 6 <= len(exts) <= 9


def test_policy_gate_denies_personal_profiling_and_unapproved_actions():
    gate = PolicyGate(ROOT / "config" / "workstation_policy.yaml")

    # Deny personal profiling mode & isolated providers
    d_mode = gate.evaluate_action(
        AdapterRequest(action_id="1", tool_id="spider_native_dns", capability="DNS_ENUMERATION", target_value="x"),
        investigation_mode="PERSONAL_FOOTPRINT",
    )
    assert not d_mode.allowed
    assert d_mode.reason_code == "DENY_ISOLATED_PERSONAL_MODE"

    for cap, pid in [("USERNAME_DISCOVERY", "maigret"), ("BROWSER_PERSONAL_DISCOVERY", "coccoc_browser")]:
        d_iso = gate.evaluate_action(
            AdapterRequest(action_id="2", tool_id=pid, capability=cap, target_value="user1")
        )
        assert not d_iso.allowed
        assert d_iso.reason_code == "DENY_PERSONAL_PROFILING_ISOLATED"

    # Deny unapproved external file upload & paid call
    d_upload = gate.evaluate_action(
        AdapterRequest(action_id="3", tool_id="google_lens", capability="REVERSE_IMAGE_SEARCH", target_value="img.png", external_upload="FILE_OR_IMAGE", human_approved=False)
    )
    assert not d_upload.allowed and d_upload.requires_human_approval

    d_paid = gate.evaluate_action(
        AdapterRequest(action_id="4", tool_id="shodan_web", capability="INTERNET_INTELLIGENCE", target_value="1.2.3.4", paid_cost_usd=1.0, human_approved=False)
    )
    assert not d_paid.allowed and d_paid.requires_human_approval

    # Allow safe passive public query
    d_ok = gate.evaluate_action(
        AdapterRequest(action_id="5", tool_id="spider_native_dns", capability="DNS_ENUMERATION", target_value="example.invalid", scope="PUBLIC_INFRASTRUCTURE")
    )
    assert d_ok.allowed


def test_prompt_injection_sanitization_and_immutable_evidence(tmp_path):
    fixture = json.loads((ROOT / "tests" / "fixtures" / "workstation" / "sample_case.json").read_text(encoding="utf-8"))
    sanitized = sanitize_untrusted_text(fixture["prompt_injection_sample"])
    assert sanitized["trust_level"] == "UNTRUSTED_DATA_NOT_INSTRUCTIONS"
    assert sanitized["injection_detected"] is True

    case_dir = init_case_workspace(tmp_path, "CASE_TEST_01", ROOT / "academy" / "templates")
    rec = record_evidence_artifact(
        case_dir,
        "EV_001",
        fixture["raw_payload_sample"].encode("utf-8"),
        source_url=fixture["harmless_url"],
        acquisition_method="LOCAL_FIXTURE",
        mime_type="application/json",
        tool_name_version="spider-test/1.0",
        related_claims=["CL_001"],
        ext="json",
    )
    assert len(rec.sha256) == 64
    with pytest.raises(EvidenceImmutabilityError):
        record_evidence_artifact(
            case_dir,
            "EV_001",
            b"tampered",
            source_url=fixture["harmless_url"],
            acquisition_method="LOCAL_FIXTURE",
            mime_type="application/json",
            tool_name_version="spider-test/1.0",
            ext="json",
        )


@pytest.mark.asyncio
async def test_harmless_fixture_workflow_execution(tmp_path):
    res = await run_harmless_fixture_workflow(tmp_path)
    assert res["run_status"] == "COMPLETED"
    assert res["observations_collected"] >= 1
    assert res["entities_count"] >= 2
    assert res["assertions_count"] >= 1


@pytest.mark.skipif(os.name != "nt", reason="Windows workstation check")
def test_desktop_shortcut_and_isolated_profile_paths():
    import subprocess
    ps = r'''
    $wsh = New-Object -ComObject WScript.Shell
    $lnk = $wsh.CreateShortcut((Join-Path ([Environment]::GetFolderPath("Desktop")) "SPIDER OSINT Workstation.lnk"))
    Write-Output ($lnk.TargetPath + "|" + $lnk.Arguments)
    '''
    out = subprocess.check_output(["powershell", "-NoProfile", "-Command", ps], text=True).strip()
    target, args = out.split("|", 1)
    assert target.lower().endswith("chrome.exe")
    assert r"D:\SPIDER_LOCAL\browser\human" in args
    assert "workstation/dashboard/index.html" in args
    assert "--remote-debugging-port" not in args
    assert "--disable-web-security" not in args
