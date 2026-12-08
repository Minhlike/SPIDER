"""Workflow schema validator, dry-run planner, and harmless fixture runner."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

import jsonschema
import yaml

from spider.models.budget import ExecutionBudget
from spider.models.enums import ObservableType
from spider.providers.fake.provider_a import FakeProviderA
from spider.providers.fake.provider_b import FakeProviderB
from spider.service.service import SpiderService
from spider.workstation.contracts import AdapterRequest, PolicyGate


ROOT = Path(__file__).resolve().parents[3]


def validate_workflow_file(workflow_path: Path, schema_path: Path, registry_path: Path, skills_dir: Path) -> Dict[str, Any]:
    workflow = yaml.safe_load(workflow_path.read_text(encoding="utf-8"))
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    jsonschema.validate(instance=workflow, schema=schema)

    registry = json.loads(registry_path.read_text(encoding="utf-8"))
    valid_tool_ids = {t["id"] for t in registry["tools"]}
    for tid in workflow["tool_ids"] + workflow["fallback_ids"]:
        if tid not in valid_tool_ids:
            raise ValueError(f"Workflow {workflow['id']} references unknown tool_id '{tid}'")

    for skill_name in workflow["skills"]:
        skill_md = skills_dir / skill_name / "SKILL.md"
        if not skill_md.exists():
            raise ValueError(f"Workflow {workflow['id']} references missing skill '{skill_name}'")

    return workflow


def dry_run_workflow(
    workflow_path: Path,
    target_value: str,
    *,
    policy_gate: PolicyGate | None = None,
    registry_path: Path = ROOT / "config" / "tool_registry.json",
    schema_path: Path = ROOT / "workflows" / "workflow.schema.json",
    skills_dir: Path = ROOT / "skills",
    human_approved: bool = False,
) -> Dict[str, Any]:
    wf = validate_workflow_file(workflow_path, schema_path, registry_path, skills_dir)
    gate = policy_gate or PolicyGate(ROOT / "config" / "workstation_policy.yaml")
    registry = json.loads(registry_path.read_text(encoding="utf-8"))
    tools_by_id = {t["id"]: t for t in registry["tools"]}

    steps: List[Dict[str, Any]] = []
    for tid in wf["tool_ids"]:
        tool = tools_by_id[tid]
        req = AdapterRequest(
            action_id=f"dryrun:{wf['id']}:{tid}",
            tool_id=tid,
            capability=tool["capabilities"][0],
            target_value=target_value,
            scope=tool["allowed_scope"],
            external_upload=tool["external_upload"],
            paid_cost_usd=0.0,
            human_approved=human_approved,
        )
        decision = gate.evaluate_action(req)
        steps.append({
            "tool_id": tid,
            "automation_method": tool["automation_method"],
            "integration_status": tool["integration_status"],
            "allowed": decision.allowed,
            "reason_code": decision.reason_code,
            "requires_human_approval": decision.requires_human_approval,
        })

    return {
        "workflow_id": wf["id"],
        "target": target_value,
        "retry_limit": wf["retry_limit"],
        "paid_budget_default": wf["paid_budget_default"],
        "stop_conditions": wf["stop_conditions"],
        "steps": steps,
        "status": "DRY_RUN_READY",
    }


async def run_harmless_fixture_workflow(tmp_dir: Path) -> Dict[str, Any]:
    """Executes an offline fixture workflow via SpiderService + SQLite WAL + SHA-256 provenance."""
    service = SpiderService(
        db_path=str(tmp_dir / "workstation_fixture.db"),
        artifacts_dir=str(tmp_dir / "runs"),
    )
    service.provider_manager.register_adapter(FakeProviderA())
    service.provider_manager.register_adapter(FakeProviderB())
    cap_sub = service.capability_registry.get_capability("SUBDOMAIN_DISCOVERY")
    if cap_sub:
        cap_sub.default_providers = ["fake_a"]
    cap_infra = service.capability_registry.get_capability("INFRASTRUCTURE_DISCOVERY")
    if cap_infra:
        cap_infra.default_providers = ["fake_b"]
    await service.start()
    try:
        case = await service.create_case(name="Workstation Fixture Dry Verification", tags=["fixture", "workstation"])
        await service.add_target(case["id"], "example.invalid", ObservableType.DOMAIN, scope_authorized=False)
        run_res = await service.investigate(
            case["id"],
            budget=ExecutionBudget(max_depth=1, max_entities=20, max_requests=10),
        )
        entities = await service.get_case_entities(case["id"])
        assertions = await service.get_case_assertions(case["id"])
        return {
            "case_id": case["id"],
            "run_status": run_res["status"],
            "observations_collected": run_res["observations_collected"],
            "entities_count": len(entities),
            "assertions_count": len(assertions),
        }
    finally:
        await service.stop()
