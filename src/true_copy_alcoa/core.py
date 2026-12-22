"""True-copy and ALCOA+ checks for fictional NorthHarvest Biologics records.

Offline teaching model only. It encodes checks described in the companion
document; it is not legal advice and does not decide regulatory compliance.
"""
from dataclasses import dataclass, field

ALCOA_PLUS = ("attributable", "legible", "contemporaneous",
              "original_or_true_copy", "accurate", "complete",
              "consistent", "enduring", "available")

@dataclass
class CopyCandidate:
    record_id: str
    record_kind: str            # "static" or "dynamic"
    copy_format: str            # "scan", "pdf", "native_with_metadata", ...
    pages_expected: int
    pages_captured: int
    legible: bool = True
    content_complete: bool = True     # every value, signature, correction, note
    meaning_preserved: bool = True    # context, structure, metadata
    verified_by_dated_signature: bool = False
    generated_by_validated_process: bool = False
    secure_storage: bool = True
    audit_trail: bool = True
    double_sided_checked: bool = True

@dataclass
class Verdict:
    record_id: str
    is_true_copy: bool
    reasons: list = field(default_factory=list)

def assess_true_copy(c):
    """A true copy needs complete content, preserved meaning, verification."""
    reasons = []
    if c.record_kind not in ("static", "dynamic"):
        reasons.append(f"unknown record kind: {c.record_kind}")
    if c.record_kind == "dynamic" and c.copy_format in ("scan", "pdf", "printout"):
        reasons.append("dynamic record: a fixed image loses the ability to "
                       "reconstruct/reprocess the analysis; keep native data + metadata")
    if c.pages_captured < c.pages_expected:
        reasons.append(f"missing pages: captured {c.pages_captured} of {c.pages_expected}")
    if not c.double_sided_checked:
        reasons.append("double-sided pages not checked; backs of pages may be missing")
    if not c.legible:
        reasons.append("not legible: small handwriting/corrections cannot be read")
    if not c.content_complete:
        reasons.append("content incomplete: a value, signature, correction or note is missing")
    if not c.meaning_preserved:
        reasons.append("meaning not preserved: context/structure/metadata lost")
    if not (c.verified_by_dated_signature or c.generated_by_validated_process):
        reasons.append("not verified: needs a dated signature or a validated process")
    if not c.secure_storage:
        reasons.append("copy is a regulated record but storage is not access-controlled")
    if not c.audit_trail:
        reasons.append("no audit trail for the copy")
    return Verdict(c.record_id, not reasons, reasons)

def may_destroy_original(c, documented_risk_assessment=False, quality_approved=False):
    """Destroying originals is never automatic, even with a true copy."""
    v = assess_true_copy(c)
    blockers = []
    if not v.is_true_copy:
        blockers.append("copy is not a verified true copy")
    if not documented_risk_assessment:
        blockers.append("no documented risk assessment for destroying the original")
    if not quality_approved:
        blockers.append("quality system has not approved destruction")
    return (not blockers), blockers

@dataclass
class ExtractedField:
    name: str
    value: str
    source_page: int | None
    captured_by: str            # person or system identity
    flags: dict                 # ALCOA+ flag -> bool

def alcoa_plus_report(f):
    missing = [k for k in ALCOA_PLUS if not f.flags.get(k, False)]
    if f.source_page is None and "original_or_true_copy" not in missing:
        missing.append("source_link")
    if not f.captured_by and "attributable" not in missing:
        missing.append("attributable")
    return {"field": f.name, "passed": not missing,
            "score": f"{len(ALCOA_PLUS) - len([m for m in missing if m in ALCOA_PLUS])}/{len(ALCOA_PLUS)}",
            "missing": missing}

# Predicate-rule completeness for a batch record (teaching model of the
# "complete information, including who performed and checked each step" idea).
REQUIRED_STEP_FIELDS = ("step", "value", "performed_by", "checked_by")

def batch_record_gaps(steps):
    gaps = []
    if not steps:
        return ["batch record has no steps"]
    for i, s in enumerate(steps):
        for k in REQUIRED_STEP_FIELDS:
            if not str(s.get(k, "")).strip():
                gaps.append(f"step {i + 1}: missing {k}")
    return gaps
