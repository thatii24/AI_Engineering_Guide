# Project 01 - Python CLI tool

## Goal

Build a command-line study tracker that records study sessions for each roadmap phase and shows progress. It practises Python basics: functions, dicts, files, JSON, exceptions, classes, modules and command-line arguments with argparse.

## Requirements

- Add a study session: phase, minutes, optional note and date.
- List sessions, optionally filtered by phase.
- Show a summary: total time, time per phase, sessions per phase.
- Delete a session by its id.
- Save data to a JSON file so it is kept between runs.
- Handle bad input with clear error messages (no crash tracebacks for normal mistakes).
- Use only the Python standard library.

## Files

- study_tracker.py - the complete implementation (argparse subcommands, JSON storage).
- test_study_tracker.py - small automated tests that use a temporary data file.
- sample_sessions.json - example data you can load with --data.

## How to run

Open a terminal in this folder:

    python study_tracker.py --help
    python study_tracker.py add --phase "Phase 1" --minutes 90 --note "Python basics"
    python study_tracker.py add -p "Phase 1" -m 45 -n "Git practice" --date 2026-12-18
    python study_tracker.py list
    python study_tracker.py list --phase "Phase 1"
    python study_tracker.py summary
    python study_tracker.py delete 2
    python study_tracker.py demo          # shows every feature using a temporary file

Use another data file:

    python study_tracker.py --data sample_sessions.json summary

Run the tests:

    python test_study_tracker.py

## How the code is organised

1. Storage: load_sessions() and save_sessions() read and write JSON safely.
2. Logic: add_session(), delete_session(), summarise() work on plain lists of dicts, which makes them easy to test.
3. Commands: cmd_add(), cmd_list(), cmd_summary(), cmd_delete() print results for the user.
4. CLI: build_parser() defines the subcommands; main() connects everything and turns errors into messages.

## Milestones

1. Print "hello" from a script and read arguments with sys.argv.
2. Add argparse with one subcommand (add) and store sessions in a Python list.
3. Save and load the list as JSON.
4. Add list and summary.
5. Add delete and input validation.
6. Write tests and a README.

## Stretch goals

- Add a weekly goal (e.g. 600 minutes) and show progress as a percentage and a text bar.
- Export sessions to CSV.
- Add edit to change a session.
- Show a streak: how many days in a row you studied.
- Group the summary by week or month.
- Colour the output with ANSI codes.
