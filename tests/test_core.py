from true_copy_alcoa.core import *

def good(**kw):
    base = dict(record_id="BR-1", record_kind="static", copy_format="scan",
                pages_expected=10, pages_captured=10,
                verified_by_dated_signature=True)
    base.update(kw); return CopyCandidate(**base)

def test_verified_static_scan_passes(): assert assess_true_copy(good()).is_true_copy
def test_validated_process_also_verifies():
    assert assess_true_copy(good(verified_by_dated_signature=False,
        generated_by_validated_process=True)).is_true_copy
def test_unverified_fails():
    v = assess_true_copy(good(verified_by_dated_signature=False))
    assert not v.is_true_copy and any("not verified" in r for r in v.reasons)
def test_missing_pages_fail():
    assert not assess_true_copy(good(pages_captured=9)).is_true_copy
def test_illegible_fails(): assert not assess_true_copy(good(legible=False)).is_true_copy
def test_incomplete_content_fails():
    assert not assess_true_copy(good(content_complete=False)).is_true_copy
def test_meaning_lost_fails():
    assert not assess_true_copy(good(meaning_preserved=False)).is_true_copy
def test_double_sided_unchecked_fails():
    assert not assess_true_copy(good(double_sided_checked=False)).is_true_copy
def test_insecure_storage_fails():
    assert not assess_true_copy(good(secure_storage=False)).is_true_copy
def test_no_audit_trail_fails():
    assert not assess_true_copy(good(audit_trail=False)).is_true_copy
def test_dynamic_pdf_fails_even_validated():
    v = assess_true_copy(good(record_kind="dynamic", copy_format="pdf",
        verified_by_dated_signature=False, generated_by_validated_process=True))
    assert not v.is_true_copy
def test_dynamic_native_passes():
    assert assess_true_copy(good(record_kind="dynamic",
        copy_format="native_with_metadata")).is_true_copy
def test_unknown_kind_fails():
    assert not assess_true_copy(good(record_kind="mystery")).is_true_copy
def test_destroy_blocked_without_assessment():
    ok, blockers = may_destroy_original(good()); assert not ok and blockers
def test_destroy_blocked_without_quality():
    assert may_destroy_original(good(), True, False)[0] is False
def test_destroy_allowed_when_all_conditions():
    assert may_destroy_original(good(), True, True)[0] is True
def test_destroy_blocked_if_not_true_copy():
    assert may_destroy_original(good(pages_captured=1), True, True)[0] is False

ALL_TRUE = {k: True for k in ALCOA_PLUS}
def test_alcoa_full_pass():
    r = alcoa_plus_report(ExtractedField("x", "1", 3, "op", dict(ALL_TRUE)))
    assert r["passed"] and r["score"] == "9/9"
def test_alcoa_missing_flag_named():
    f = dict(ALL_TRUE); f["enduring"] = False
    r = alcoa_plus_report(ExtractedField("x", "1", 3, "op", f))
    assert not r["passed"] and r["missing"] == ["enduring"]
def test_alcoa_no_source_page_fails():
    r = alcoa_plus_report(ExtractedField("x", "1", None, "op", dict(ALL_TRUE)))
    assert not r["passed"]
def test_alcoa_no_actor_fails():
    r = alcoa_plus_report(ExtractedField("x", "1", 3, "", dict(ALL_TRUE)))
    assert not r["passed"]

def test_batch_complete_no_gaps():
    steps = [{"step":"a","value":"1","performed_by":"p","checked_by":"c"}]
    assert batch_record_gaps(steps) == []
def test_batch_missing_checker_gap():
    steps = [{"step":"a","value":"1","performed_by":"p","checked_by":""}]
    assert batch_record_gaps(steps) == ["step 1: missing checked_by"]
def test_batch_empty_is_gap(): assert batch_record_gaps([]) == ["batch record has no steps"]
