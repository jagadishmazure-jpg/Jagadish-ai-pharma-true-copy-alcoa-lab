import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))
from true_copy_alcoa.core import *

checks = []
def check(name, cond):
    checks.append(cond); print(("PASS" if cond else "FAIL") + ": " + name)

good = CopyCandidate("BR-1", "static", "scan", 10, 10, verified_by_dated_signature=True)
check("verified static scan is a true copy", assess_true_copy(good).is_true_copy)
check("unverified scan rejected (reject case)",
      not assess_true_copy(CopyCandidate("BR-2","static","scan",10,10)).is_true_copy)
check("dynamic record as PDF rejected even if validated process (bypass rejected)",
      not assess_true_copy(CopyCandidate("C-1","dynamic","pdf",2,2,
          generated_by_validated_process=True)).is_true_copy)
check("dynamic record kept native with metadata can pass",
      assess_true_copy(CopyCandidate("C-2","dynamic","native_with_metadata",2,2,
          generated_by_validated_process=True)).is_true_copy)
check("missing pages rejected",
      not assess_true_copy(CopyCandidate("BR-3","static","scan",10,9,
          verified_by_dated_signature=True)).is_true_copy)
check("destroy original blocked without risk assessment (bypass rejected)",
      may_destroy_original(good)[0] is False)
check("destroy original allowed only assessed + approved + true copy",
      may_destroy_original(good, True, True)[0] is True)
check("batch gaps name the missing checker",
      batch_record_gaps([{"step":"s","value":"v","performed_by":"a","checked_by":""}])
      == ["step 1: missing checked_by"])
print("GATE:", "PASS" if all(checks) else "FAIL")
sys.exit(0 if all(checks) else 1)
