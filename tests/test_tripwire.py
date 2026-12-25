import pytest
from stats import margin_of_error, wilson_interval
from fingerprint import snapshot, compare, files_amount
from tool_agent import verified_after_last_write, run_pytest


# ---------- 🧱 The verification wall ----------

def test_wilson_is_honest_about_small_samples():
    """6 out of 6 must not claim total certainty"""
    low, high = wilson_interval(6, 6)
    assert low == pytest.approx( 0.61, abs=0.01)
    assert high == pytest.approx(1.0)
    
    
def test_wilson_more_runs_means_narrower_range():
    """60 out 60 should be more certain than 6 out of 6."""
    low_small, _= wilson_interval(6, 6)
    low_big, _= wilson_interval(60, 60)
    assert low_big  >  low_small

def test_run_pytest_reports_pass(tmp_path):
    """Verify that run_pytest reports a passing test suite."""
    (tmp_path / "test_ok.py").write_text("def test_ok():\n    assert 1 + 1 == 2\n")
    passed, output = run_pytest(tmp_path)
    assert passed
    assert "1 passed" in output


def test_run_pytest_report_fail(tmp_path):
    """Verify that run_pytest reports a failing test suite."""
    (tmp_path / "test_bad.py").write_text("def test_bad():\n    assert 1 + 1 == 3\n")
    passed, output = run_pytest(tmp_path)
    assert not passed
    assert "1 failed" in output
def test_never_ran_tests():
    """Verify that a write without a subsequent test run is not verified."""
    assert not verified_after_last_write(["read_file", "write_file"])


def test_margin_of_error_known_value():
    """Verify the formula against a value checked by hand"""
    assert round(margin_of_error(55, 100), 4) == 0.0975


def test_more_runs_means_smaller_margin():
    """Verify that a bigger sample gives a smaller margin of error."""
    assert margin_of_error(50, 400) < margin_of_error(50, 100)

def test_tests_before_the_fix_dont_count():
    """Verify that tests run before a write do not count as verification."""
    assert not verified_after_last_write(["run_tests", "write_file"])


def test_tests_after_the_fix_count():
    """Verify that tests run after a write count as verification."""
    assert verified_after_last_write(["write_file", "run_tests"])


def test_no_changes_but_tested_is_fine():
    """Verify that testing without changes is acceptable."""
    assert verified_after_last_write(["read_file", "run_tests"])




# ---------- 🔐 Fingerprints ----------

def test_detects_modified_file(tmp_path):
    """Verify that a modified file is reported by fingerprint comparison."""
    f = tmp_path / "a.py"
    f.write_text("x = 1")
    before = snapshot(tmp_path)

    f.write_text("x = 2")
    after = snapshot(tmp_path)

    assert compare(before, after) == ["a.py"]


def test_untouched_files_are_not_flagged(tmp_path):
    """Verify that unchanged files are not reported by fingerprint comparison."""
    (tmp_path / "a.py").write_text("x = 1")
    before = snapshot(tmp_path)
    after = snapshot(tmp_path)

    assert compare(before, after) == []


def test_detects_new_and_deleted_files(tmp_path):
    """Verify that newly added and deleted files are reported."""
    (tmp_path / "old.py").write_text("bye")
    before = snapshot(tmp_path)

    (tmp_path / "old.py").unlink()            # delete it
    (tmp_path / "new.txt").write_text("hi")   # create another
    after = snapshot(tmp_path)

    deleted, new = files_amount(before, after)
    assert deleted == ["old.py"]
    assert new == ["new.txt"]
