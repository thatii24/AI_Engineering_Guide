#!/usr/bin/env python3
"""Study tracker: a small command-line tool for logging study sessions.

Examples:
    python study_tracker.py add --phase "Phase 1" --minutes 90 --note "Python basics"
    python study_tracker.py list
    python study_tracker.py summary
    python study_tracker.py delete 1
    python study_tracker.py demo
"""

import argparse
import json
import sys
import tempfile
from datetime import date
from pathlib import Path

DEFAULT_DATA = Path(__file__).resolve().parent / "sessions.json"


class TrackerError(Exception):
    """An error caused by bad user input or bad data; printed without a traceback."""


# ---------------------------------------------------------------- storage ---
def load_sessions(path):
    """Return the list of sessions stored in path (empty list if the file does not exist)."""
    path = Path(path)
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise TrackerError(f"{path} is not valid JSON: {exc}") from exc
    if not isinstance(data, list):
        raise TrackerError(f"{path} should contain a JSON list of sessions")
    return data


def save_sessions(path, sessions):
    """Write sessions to path as nicely formatted JSON."""
    Path(path).write_text(json.dumps(sessions, indent=2, ensure_ascii=False), encoding="utf-8")


# ------------------------------------------------------------------ logic ---
def next_id(sessions):
    return max((s["id"] for s in sessions), default=0) + 1


def validate_date(text):
    try:
        return date.fromisoformat(text).isoformat()
    except ValueError as exc:
        raise TrackerError(f"invalid date {text!r}; use YYYY-MM-DD") from exc


def add_session(sessions, phase, minutes, note="", day=None):
    phase = phase.strip()
    if not phase:
        raise TrackerError("phase cannot be empty")
    if minutes <= 0:
        raise TrackerError("minutes must be a positive number")
    session = {
        "id": next_id(sessions),
        "date": validate_date(day) if day else date.today().isoformat(),
        "phase": phase,
        "minutes": int(minutes),
        "note": note.strip(),
    }
    sessions.append(session)
    return session


def delete_session(sessions, session_id):
    for i, s in enumerate(sessions):
        if s["id"] == session_id:
            return sessions.pop(i)
    raise TrackerError(f"no session with id {session_id}")


def filter_sessions(sessions, phase=None):
    if phase is None:
        return list(sessions)
    return [s for s in sessions if s["phase"].lower() == phase.strip().lower()]


def summarise(sessions):
    """Return {phase: {"minutes": int, "sessions": int}} plus totals."""
    per_phase = {}
    for s in sessions:
        entry = per_phase.setdefault(s["phase"], {"minutes": 0, "sessions": 0})
        entry["minutes"] += s["minutes"]
        entry["sessions"] += 1
    total = sum(s["minutes"] for s in sessions)
    return {"per_phase": per_phase, "total_minutes": total, "total_sessions": len(sessions)}


def format_minutes(minutes):
    hours, mins = divmod(int(minutes), 60)
    return f"{hours}h {mins:02d}m" if hours else f"{mins}m"


def text_bar(value, maximum, width=20):
    filled = 0 if maximum <= 0 else round(width * value / maximum)
    return "#" * filled + "-" * (width - filled)


# --------------------------------------------------------------- commands ---
def cmd_add(args):
    sessions = load_sessions(args.data)
    s = add_session(sessions, args.phase, args.minutes, args.note or "", args.date)
    save_sessions(args.data, sessions)
    print(f"Added #{s['id']}: {s['date']} | {s['phase']} | {format_minutes(s['minutes'])}"
          + (f" | {s['note']}" if s["note"] else ""))


def cmd_list(args):
    sessions = filter_sessions(load_sessions(args.data), args.phase)
    if not sessions:
        print("No sessions yet. Add one with: python study_tracker.py add -p \"Phase 1\" -m 60")
        return
    print(f"{'ID':>3}  {'Date':<10}  {'Phase':<28}  {'Time':>8}  Note")
    print("-" * 75)
    for s in sorted(sessions, key=lambda s: (s["date"], s["id"])):
        print(f"{s['id']:>3}  {s['date']:<10}  {s['phase'][:28]:<28}  {format_minutes(s['minutes']):>8}  {s['note']}")


def cmd_summary(args):
    sessions = load_sessions(args.data)
    summary = summarise(sessions)
    if not sessions:
        print("No sessions yet.")
        return
    print(f"Total: {format_minutes(summary['total_minutes'])} in {summary['total_sessions']} session(s)")
    biggest = max(v["minutes"] for v in summary["per_phase"].values())
    for phase, v in sorted(summary["per_phase"].items()):
        share = v["minutes"] / summary["total_minutes"] * 100
        print(f"  {phase[:28]:<28} {format_minutes(v['minutes']):>8}  {text_bar(v['minutes'], biggest)} "
              f"{share:5.1f}%  ({v['sessions']} session(s))")


def cmd_delete(args):
    sessions = load_sessions(args.data)
    removed = delete_session(sessions, args.id)
    save_sessions(args.data, sessions)
    print(f"Deleted #{removed['id']}: {removed['phase']} | {format_minutes(removed['minutes'])}")


def cmd_demo(args):
    """Run every feature against a temporary file so real data is never touched."""
    with tempfile.TemporaryDirectory(prefix="study_tracker_demo_") as tmp:
        data = str(Path(tmp) / "demo_sessions.json")
        steps = [
            ["--data", data, "add", "-p", "Phase 1", "-m", "90", "-n", "Python basics", "--date", "2026-12-14"],
            ["--data", data, "add", "-p", "Phase 1", "-m", "45", "-n", "Git practice", "--date", "2026-12-15"],
            ["--data", data, "add", "-p", "Phase 1", "-m", "60", "-n", "NumPy and pandas", "--date", "2026-12-16"],
            ["--data", data, "add", "-p", "Phase 2", "-m", "30", "-n", "Reading ahead", "--date", "2026-12-17"],
            ["--data", data, "list"],
            ["--data", data, "summary"],
            ["--data", data, "delete", "2"],
            ["--data", data, "list", "--phase", "Phase 1"],
            ["--data", data, "delete", "99"],   # expected error
            ["--data", data, "add", "-p", "Phase 1", "-m", "-5"],  # expected error
        ]
        for step in steps:
            print("\n$ python study_tracker.py " + " ".join(
                a if " " not in a else f'"{a}"' for a in step if a not in ("--data", data)))
            try:
                main(step)
            except SystemExit:
                pass
    print("\nDemo finished (temporary data removed).")


# -------------------------------------------------------------------- CLI ---
def build_parser():
    parser = argparse.ArgumentParser(description="Track study sessions for your AI engineering roadmap.")
    parser.add_argument("--data", default=str(DEFAULT_DATA),
                        help="JSON file used to store sessions (default: sessions.json next to this script)")
    sub = parser.add_subparsers(dest="command")

    p_add = sub.add_parser("add", help="add a study session")
    p_add.add_argument("-p", "--phase", required=True, help='phase name, e.g. "Phase 1"')
    p_add.add_argument("-m", "--minutes", required=True, type=int, help="minutes studied")
    p_add.add_argument("-n", "--note", default="", help="optional note")
    p_add.add_argument("--date", help="date as YYYY-MM-DD (default: today)")
    p_add.set_defaults(func=cmd_add)

    p_list = sub.add_parser("list", help="list study sessions")
    p_list.add_argument("--phase", help="only show this phase")
    p_list.set_defaults(func=cmd_list)

    p_sum = sub.add_parser("summary", help="show totals per phase")
    p_sum.set_defaults(func=cmd_summary)

    p_del = sub.add_parser("delete", help="delete a session by id")
    p_del.add_argument("id", type=int, help="session id shown by list")
    p_del.set_defaults(func=cmd_delete)

    p_demo = sub.add_parser("demo", help="demonstrate every feature with temporary data")
    p_demo.set_defaults(func=cmd_demo)
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if not args.command:
        parser.print_help()
        return 0
    try:
        args.func(args)
    except TrackerError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
