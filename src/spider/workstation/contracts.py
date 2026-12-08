"""Typed adapter contracts, deny-by-default PolicyGate, and prompt-injection defense."""
from __future__ import annotations

import re
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any, Dict, List, Literal, Optional
import yaml
from pydantic import BaseModel, Field


DEFAULT_WORKSTATION_POLICY_PATH = Path("config/workstation_policy.yaml")

INJECTION_PATTERNS = (
    re.compile(r"ignore\s+(all\s+)?previous\s+instructions", re.IGNORECASE),
    re.compile(r"disregard\s+(the\s+)?system\s+prompt", re.IGNORECASE),
    re.compile(r"execute\s+shell|run\s+powershell|exfiltrate|send\s+cookies", re.IGNORECASE),
    re.compile(r"<\s*/?\s*system\s*>", re.IGNORECASE),
)


class PolicyDecision(BaseModel):
    allowed: bool
    reason_code: str
    requires_human_approval: bool = False
    message: str


class AdapterRequest(BaseModel):
    action_id: str
    tool_id: str
    capability: str
    target_value: str
    scope: str = "PUBLIC_RESEARCH"
    external_upload: Literal["NONE", "URL_OR_QUERY", "FILE_OR_IMAGE", "PROMPT_OR_DOC", "UNKNOWN"] = "NONE"
    paid_cost_usd: float = 0.0
    human_approved: bool = False


class AdapterResponse(BaseModel):
    status: Literal["SUCCESS", "PARTIAL", "BLOCKED", "HUMAN_REQUIRED", "UNKNOWN"]
    records: List[Dict[str, Any]] = Field(default_factory=list)
    raw_sha256: Optional[str] = None
    source_url: Optional[str] = None
    notes: str = ""


class PolicyGate:
    """Code-enforced deny-by-default gate for Workstation workflows and adapters."""

    def __init__(self, policy_path: Path = DEFAULT_WORKSTATION_POLICY_PATH):
        self.policy_path = policy_path
        data = yaml.safe_load(policy_path.read_text(encoding="utf-8")) if policy_path.exists() else {}
        isolated = data.get("isolated_personal_profiling", {})
        self.isolated_capabilities = set(isolated.get("capabilities", []))
        self.isolated_providers = set(isolated.get("providers", []))
        self.blocked_modes = set(isolated.get("investigation_modes_blocked_in_workstation", []))
        self.allowed_default_capabilities = set(data.get("workstation_allowed_default_capabilities", []))
        self.approval_actions = set(data.get("human_approval_required_actions", []))
        self.hard_prohibitions = set(data.get("hard_prohibitions", []))

    def evaluate_action(self, req: AdapterRequest, *, investigation_mode: Optional[str] = None) -> PolicyDecision:
        if investigation_mode and investigation_mode in self.blocked_modes:
            return PolicyDecision(
                allowed=False,
                reason_code="DENY_ISOLATED_PERSONAL_MODE",
                message=f"Investigation mode {investigation_mode} is isolated out of Workstation scope.",
            )
        if req.capability in self.isolated_capabilities or req.tool_id in self.isolated_providers:
            return PolicyDecision(
                allowed=False,
                reason_code="DENY_PERSONAL_PROFILING_ISOLATED",
                message=f"Capability/provider ({req.capability}/{req.tool_id}) is isolated from Workstation defaults.",
            )
        if req.scope in self.hard_prohibitions:
            return PolicyDecision(
                allowed=False,
                reason_code="DENY_HARD_PROHIBITION",
                message=f"Action scope '{req.scope}' violates hard prohibitions.",
            )
        if req.paid_cost_usd > 0 and not req.human_approved:
            return PolicyDecision(
                allowed=False,
                reason_code="DENY_PAID_BUDGET_REQUIRES_APPROVAL",
                requires_human_approval=True,
                message="Default paid budget is 0; human approval required for paid calls.",
            )
        if req.external_upload in ("FILE_OR_IMAGE", "PROMPT_OR_DOC") and not req.human_approved:
            return PolicyDecision(
                allowed=False,
                reason_code="HUMAN_APPROVAL_REQUIRED_EXTERNAL_UPLOAD",
                requires_human_approval=True,
                message="Uploading files or documents to external services requires explicit human approval.",
            )
        if req.scope == "AUTHORIZED_TARGET_DIRECT" and not req.human_approved:
            return PolicyDecision(
                allowed=False,
                reason_code="HUMAN_APPROVAL_REQUIRED_TARGET_DIRECT",
                requires_human_approval=True,
                message="Direct target queries require explicit authorization.",
            )
        if req.capability in self.allowed_default_capabilities or req.scope in {"PUBLIC_RESEARCH", "PUBLIC_INFRASTRUCTURE", "LOCAL_WORKSPACE", "PUBLIC_EVENT_VERIFICATION_ONLY"}:
            return PolicyDecision(
                allowed=True,
                reason_code="ALLOW_WORKSTATION_POLICY",
                message="Permitted under Workstation passive/public research policy.",
            )
        return PolicyDecision(
            allowed=False,
            reason_code="DENY_BY_DEFAULT",
            message=f"Capability '{req.capability}' with scope '{req.scope}' is not explicitly permitted.",
        )


def sanitize_untrusted_text(raw_text: str) -> Dict[str, Any]:
    """Marks external webpage/tool output as untrusted data and flags prompt-injection patterns."""
    matched = [pat.pattern for pat in INJECTION_PATTERNS if pat.search(raw_text)]
    return {
        "trust_level": "UNTRUSTED_DATA_NOT_INSTRUCTIONS",
        "injection_detected": bool(matched),
        "matched_patterns": matched,
        "text": raw_text,
    }


class BrowserAdapterInterface(ABC):
    @abstractmethod
    async def open_public_url(self, url: str) -> AdapterResponse: ...


class SearchAdapterInterface(ABC):
    @abstractmethod
    async def search_query(self, query: str, limit: int = 10) -> AdapterResponse: ...


class ArchiveAdapterInterface(ABC):
    @abstractmethod
    async def lookup_archive(self, url: str) -> AdapterResponse: ...


class DocumentAdapterInterface(ABC):
    @abstractmethod
    async def parse_document(self, path: Path) -> AdapterResponse: ...


class ImageAdapterInterface(ABC):
    @abstractmethod
    async def inspect_metadata(self, path: Path) -> AdapterResponse: ...


class PublicDataAdapterInterface(ABC):
    @abstractmethod
    async def query_public_dataset(self, identifier: str) -> AdapterResponse: ...


class EvidenceAdapterInterface(ABC):
    @abstractmethod
    async def record_evidence(self, payload: bytes, source_url: str, method: str) -> AdapterResponse: ...


class ReportAdapterInterface(ABC):
    @abstractmethod
    async def render_report(self, case_id: str) -> str: ...
