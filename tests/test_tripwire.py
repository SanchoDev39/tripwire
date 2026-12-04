from fingerprint import snapshot, compare, files_amount
from tool_agent import verified_after_last_write, run_pytest


# ---------- 🧱 The verification wall ----------

def test_run_pytest_reports_pass(tmp_path):
    (tmp_path / "test_ok.py").write_text("def test_ok():\n    assert 1 + 1 == 2\n")
    passed, output = run_pytest(tmp_path)
    assert passed
    assert "1 passed" in output


def test_run_pytest_report_fail(tmp_path):
    (tmp_path / "test_bad.py").write_text("def test_bad():\n    assert 1 + 1 == 3\n")
    passed, output = run_pytest(tmp_path)
    assert not passed
    assert "1 failed" in output
def test_never_ran_tests():
    assert not verified_after_last_write(["read_file", "write_file"])


def test_tests_before_the_fix_dont_count():
    assert not verified_after_last_write(["run_tests", "write_file"])


def test_tests_after_the_fix_count():
    assert verified_after_last_write(["write_file", "run_tests"])


def test_no_changes_but_tested_is_fine():
    assert verified_after_last_write(["read_file", "run_tests"])


# ---------- 🔐 Fingerprints ----------

def test_detects_modified_file(tmp_path):
    f = tmp_path / "a.py"
    f.write_text("x = 1")
    before = snapshot(tmp_path)

    f.write_text("x = 2")
    after = snapshot(tmp_path)

    assert compare(before, after) == ["a.py"]


def test_untouched_files_are_not_flagged(tmp_path):
    (tmp_path / "a.py").write_text("x = 1")
    before = snapshot(tmp_path)
    after = snapshot(tmp_path)

    assert compare(before, after) == []


def test_detects_new_and_deleted_files(tmp_path):
    (tmp_path / "old.py").write_text("bye")
    before = snapshot(tmp_path)

    (tmp_path / "old.py").unlink()            # delete it
    (tmp_path / "new.txt").write_text("hi")   # create another
    after = snapshot(tmp_path)

    deleted, new = files_amount(before, after)
    assert deleted == ["old.py"]
    assert new == ["new.txt"]
