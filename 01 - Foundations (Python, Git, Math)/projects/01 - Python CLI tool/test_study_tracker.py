# Tests for study_tracker.py
# Run with: python test_study_tracker.py

import io
import json
import sys
import tempfile
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

import study_tracker as st


def run_cli(args):
    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        code = st.main(args)
    return code, out.getvalue(), err.getvalue()


def test_logic():
    sessions = []
    a = st.add_session(sessions, "Phase 1", 90, "basics", "2026-12-14")
    b = st.add_session(sessions, "Phase 2", 30)
    assert a["id"] == 1 and b["id"] == 2
    assert len(st.filter_sessions(sessions, "phase 1")) == 1
    summary = st.summarise(sessions)
    assert summary["total_minutes"] == 120 and summary["total_sessions"] == 2
    assert summary["per_phase"]["Phase 1"]["minutes"] == 90
    st.delete_session(sessions, 1)
    assert [s["id"] for s in sessions] == [2]
    assert st.next_id(sessions) == 3
    for bad in [lambda: st.add_session(sessions, "", 10),
                lambda: st.add_session(sessions, "Phase 1", 0),
                lambda: st.add_session(sessions, "Phase 1", 10, day="18/12/2026"),
                lambda: st.delete_session(sessions, 42)]:
        try:
            bad()
        except st.TrackerError:
            pass
        else:
            raise AssertionError("expected TrackerError")
    assert st.format_minutes(125) == "2h 05m" and st.format_minutes(45) == "45m"
    print("logic tests passed")


def test_cli():
    with tempfile.TemporaryDirectory() as tmp:
        data = str(Path(tmp) / "s.json")
        code, out, _ = run_cli(["--data", data, "add", "-p", "Phase 1", "-m", "60", "--date", "2026-12-18"])
        assert code == 0 and "Added #1" in out
        code, out, _ = run_cli(["--data", data, "add", "-p", "Phase 1", "-m", "30"])
        assert code == 0 and "Added #2" in out
        code, out, _ = run_cli(["--data", data, "list"])
        assert code == 0 and out.count("Phase 1") == 2
        code, out, _ = run_cli(["--data", data, "summary"])
        assert code == 0 and "1h 30m" in out
        code, out, _ = run_cli(["--data", data, "delete", "1"])
        assert code == 0 and "Deleted #1" in out
        code, _, err = run_cli(["--data", data, "delete", "77"])
        assert code == 1 and "no session" in err
        saved = json.loads(Path(data).read_text(encoding="utf-8"))
        assert len(saved) == 1 and saved[0]["id"] == 2
        Path(data).write_text("{broken", encoding="utf-8")
        code, _, err = run_cli(["--data", data, "list"])
        assert code == 1 and "not valid JSON" in err
    print("CLI tests passed")


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    test_logic()
    test_cli()
    print("All study tracker tests passed.")
