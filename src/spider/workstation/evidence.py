"""Immutable case layout and SHA-256 evidence recording for SPIDER OSINT Workstation."""
from __future__ import annotations

import hashlib
import json
import re
import shutil
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field


CASE_SUBDIRS = (
    "scope",
    "plan",
    "hypotheses",
    "sources",
    "evidence",
    "timeline",
    "analysis",
    "report",
    "archives",
)
SAFE_ID_RE = re.compile(r"^[A-Za-z0-9_-]{1,64}$")


class EvidenceImmutabilityError(FileExistsError):
    """Raised if an attempt is made to overwrite an existing raw evidence record."""


class EvidenceRecord(BaseModel):
    id: str
    source_url: str
    observed_at: str
    published_at: Optional[str] = None
    acquisition_method: str
    mime_type: str
    sha256: str
    transformations: List[str] = Field(default_factory=list)
    tool_name_version: str
    related_claims: List[str] = Field(default_factory=list)
    raw_filename: str


def _validate_safe_id(value: str, label: str) -> str:
    if not SAFE_ID_RE.match(value):
        raise ValueError(f"Unsafe {label}: {value!r}")
    return value


def init_case_workspace(local_root: Path, case_id: str, templates_dir: Optional[Path] = None) -> Path:
    _validate_safe_id(case_id, "case_id")
    case_dir = local_root / "cases" / case_id
    for sub in CASE_SUBDIRS:
        (case_dir / sub).mkdir(parents=True, exist_ok=True)
    if templates_dir and templates_dir.exists():
        mapping = {
            "scope.md": "scope/scope.md",
            "investigation_plan.md": "plan/investigation_plan.md",
            "hypotheses_ach.md": "hypotheses/hypotheses_ach.md",
            "evidence_matrix.csv": "evidence/evidence_matrix.csv",
            "timeline.csv": "timeline/timeline.csv",
            "report_template.md": "report/report_draft.md",
        }
        for src_name, rel_dst in mapping.items():
            src = templates_dir / src_name
            dst = case_dir / rel_dst
            if src.exists() and not dst.exists():
                shutil.copyfile(src, dst)
    return case_dir


def record_evidence_artifact(
    case_dir: Path,
    evidence_id: str,
    raw_bytes: bytes,
    *,
    source_url: str,
    acquisition_method: str,
    mime_type: str,
    tool_name_version: str,
    published_at: Optional[str] = None,
    transformations: Optional[List[str]] = None,
    related_claims: Optional[List[str]] = None,
    ext: str = "bin",
) -> EvidenceRecord:
    _validate_safe_id(evidence_id, "evidence_id")
    _validate_safe_id(ext, "ext")
    ev_dir = case_dir / "evidence"
    ev_dir.mkdir(parents=True, exist_ok=True)

    raw_path = ev_dir / f"{evidence_id}.{ext}"
    meta_path = ev_dir / f"{evidence_id}.provenance.json"
    if raw_path.exists() or meta_path.exists():
        raise EvidenceImmutabilityError(
            f"Refusing to overwrite immutable evidence '{evidence_id}' in {ev_dir}"
        )

    sha256 = hashlib.sha256(raw_bytes).hexdigest()
    record = EvidenceRecord(
        id=evidence_id,
        source_url=source_url,
        observed_at=datetime.now(timezone.utc).isoformat(),
        published_at=published_at,
        acquisition_method=acquisition_method,
        mime_type=mime_type,
        sha256=sha256,
        transformations=transformations or [],
        tool_name_version=tool_name_version,
        related_claims=related_claims or [],
        raw_filename=raw_path.name,
    )
    raw_path.write_bytes(raw_bytes)
    meta_path.write_text(record.model_dump_json(indent=2) + "\n", encoding="utf-8")
    return record
