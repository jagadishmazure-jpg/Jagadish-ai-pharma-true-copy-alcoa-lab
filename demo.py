import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))
from true_copy_alcoa.core import (CopyCandidate, assess_true_copy,
    may_destroy_original, ExtractedField, alcoa_plus_report, batch_record_gaps)

print("NorthHarvest Biologics (fictional) - true-copy checks")
good = CopyCandidate("BR-0412", "static", "scan", 42, 42,
                     verified_by_dated_signature=True)
v = assess_true_copy(good)
print(f"{v.record_id}: true_copy={v.is_true_copy} reasons={v.reasons}")
print("destroy original, no risk assessment:", may_destroy_original(good))
print("destroy original, assessed + approved:",
      may_destroy_original(good, documented_risk_assessment=True, quality_approved=True))

chrom = CopyCandidate("CHR-77", "dynamic", "pdf", 3, 3,
                      generated_by_validated_process=True)
v = assess_true_copy(chrom)
print(f"{v.record_id}: true_copy={v.is_true_copy}")
for r in v.reasons: print(" -", r)

short = CopyCandidate("BR-0413", "static", "scan", 42, 40,
                      verified_by_dated_signature=True)
v = assess_true_copy(short)
print(f"{v.record_id}: true_copy={v.is_true_copy} reasons={v.reasons}")

flags = {k: True for k in ("attributable","legible","contemporaneous",
    "original_or_true_copy","accurate","complete","consistent","enduring","available")}
print(alcoa_plus_report(ExtractedField("hold_time_h", "4.5", 12, "scanner-02/operator-jd", flags)))
flags["accurate"] = False
print(alcoa_plus_report(ExtractedField("yield_pct", "91", 30, "scanner-02", flags)))

steps = [{"step": "charge media", "value": "1800 L", "performed_by": "OP-1", "checked_by": "OP-2"},
         {"step": "inoculate", "value": "done", "performed_by": "OP-1", "checked_by": ""}]
print("batch record gaps:", batch_record_gaps(steps))
