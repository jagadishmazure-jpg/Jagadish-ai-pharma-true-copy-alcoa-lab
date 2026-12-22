# AI in Pharma - True Copy and ALCOA+ Lab

By Aventure Cloud

## Recruiter summary

Executable true-copy, ALCOA+, destroy-original, and batch-completeness checks on fictional NorthHarvest Biologics records. Offline, deterministic, standard library only. 24 tests.

## Architecture

```mermaid
flowchart LR
  Record[Paper / PDF / native record] --> Assess[True-copy assessment]
  Assess -->|static + verified| TrueCopy[True copy]
  Assess -->|dynamic as PDF| Reject[Rejected: keep native + metadata]
  TrueCopy --> Destroy{Destroy original?}
  Destroy -->|risk assessment + quality approval| Allowed[Allowed]
  Destroy -->|otherwise| Blocked[Blocked]
```

## How it works

Core logic lives in `src/` as small dataclasses and pure functions. `demo.py` prints a worked fictional example; `eval_gate.py` checks real behaviour including reject and bypass cases and exits non-zero on failure. Knowledge notes are in `knowledge/`.

## Real run output

`python3 demo.py`:

```text
NorthHarvest Biologics (fictional) - true-copy checks
BR-0412: true_copy=True reasons=[]
destroy original, no risk assessment: (False, ['no documented risk assessment for destroying the original', 'quality system has not approved destruction'])
destroy original, assessed + approved: (True, [])
CHR-77: true_copy=False
 - dynamic record: a fixed image loses the ability to reconstruct/reprocess the analysis; keep native data + metadata
BR-0413: true_copy=False reasons=['missing pages: captured 40 of 42']
{'field': 'hold_time_h', 'passed': True, 'score': '9/9', 'missing': []}
{'field': 'yield_pct', 'passed': False, 'score': '8/9', 'missing': ['accurate']}
batch record gaps: ['step 2: missing checked_by']
```

`python3 eval_gate.py`:

```text
PASS: verified static scan is a true copy
PASS: unverified scan rejected (reject case)
PASS: dynamic record as PDF rejected even if validated process (bypass rejected)
PASS: dynamic record kept native with metadata can pass
PASS: missing pages rejected
PASS: destroy original blocked without risk assessment (bypass rejected)
PASS: destroy original allowed only assessed + approved + true copy
PASS: batch gaps name the missing checker
GATE: PASS
```

## How to run

```bash
python3 demo.py
python3 eval_gate.py
uv run --with pytest python -m pytest -q
```

## Honest limits

Fictional NorthHarvest Biologics data, offline, shown-not-run against any live plant system. This is a teaching model of the checks in the companion document, not a validated system and not legal or regulatory advice. Nothing is deployed.
