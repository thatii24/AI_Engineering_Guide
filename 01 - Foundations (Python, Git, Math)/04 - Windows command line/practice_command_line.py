# Phase 1 - Windows command line: hands-on practice with Python
# Run with: python practice_command_line.py
# Shows how Python can do the same jobs as terminal commands (list, create,
# copy, search, inspect the environment) in a safe temporary folder.
# Also prints the command-line arguments you pass, e.g.:
#   python practice_command_line.py hello 42

import os
import platform
import shutil
import sys
import tempfile
from pathlib import Path


def section(title):
    print("\n=== " + title + " ===")


section("1. Where am I?")
print("current working directory:", Path.cwd())
print("this script lives in:     ", Path(__file__).resolve().parent)
print("home folder:              ", Path.home())
print("operating system:         ", platform.system(), platform.release())
print("python executable:        ", sys.executable)
print("python version:           ", platform.python_version())

section("2. Command-line arguments (sys.argv)")
print("sys.argv =", sys.argv)
if len(sys.argv) > 1:
    print("you passed:", sys.argv[1:])
else:
    print("no extra arguments. Try: python practice_command_line.py hello 42")

section("3. Environment variables")
print("PATH has", len(os.environ.get("PATH", "").split(os.pathsep)), "entries")
print("USERNAME:", os.environ.get("USERNAME") or os.environ.get("USER"))
git_path = shutil.which("git")
print("git found at:", git_path)

section("4. Files and folders in a temporary workspace")
work = Path(tempfile.mkdtemp(prefix="cmdline_practice_"))
try:
    print("workspace:", work)

    # mkdir
    (work / "notes").mkdir()
    (work / "projects" / "demo").mkdir(parents=True)
    print("created folders: notes, projects/demo")

    # create files (like New-Item / touch)
    (work / "notes" / "day1.md").write_text("# Day 1\nLearned cd and ls.\n", encoding="utf-8")
    (work / "notes" / "day2.md").write_text("# Day 2\nLearned pipes and grep.\n", encoding="utf-8")
    (work / "projects" / "demo" / "main.py").write_text("print('hello from demo')\n", encoding="utf-8")
    (work / "readme.txt").write_text("Practice workspace\n", encoding="utf-8")

    # list (like ls)
    print("\ncontents of workspace:")
    for p in sorted(work.iterdir()):
        kind = "DIR " if p.is_dir() else "FILE"
        print(f"  {kind} {p.name}")

    # recursive search (like ls -Recurse -Filter or find)
    print("\nall .md files (recursive):")
    for p in sorted(work.rglob("*.md")):
        print("  ", p.relative_to(work))

    # read a file (like cat / Get-Content)
    print("\nday1.md says:")
    print((work / "notes" / "day1.md").read_text(encoding="utf-8").rstrip())

    # search text inside files (like Select-String / grep)
    print("text search for 'pipes':")
    for p in work.rglob("*"):
        if p.is_file():
            for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), start=1):
                if "pipes" in line:
                    print(f"  {p.relative_to(work)}:{n}: {line}")

    # copy and move (like Copy-Item / Move-Item)
    shutil.copy(work / "readme.txt", work / "readme_backup.txt")
    shutil.move(work / "readme_backup.txt", work / "notes" / "readme_backup.txt")
    print("\nafter copy + move, notes contains:", sorted(p.name for p in (work / "notes").iterdir()))

    # file info (like ls -l)
    info = (work / "readme.txt").stat()
    print("readme.txt size:", info.st_size, "bytes")

    # paths
    target = work / "projects" / "demo" / "main.py"
    print("\npath parts:", target.parts[-3:])
    print("name:", target.name, "| stem:", target.stem, "| suffix:", target.suffix)
    print("parent:", target.parent.name)
finally:
    shutil.rmtree(work, ignore_errors=True)
    print("\ncleaned up workspace:", work)

# ---------------------------------------------------------------------------
# TODO exercises (do these in the terminal first, then try them in Python):
# 1) In PowerShell, go to this folder and list all .md files recursively.
# 2) Run this script with three arguments and print how many arguments were passed.
# 3) Write Python that counts how many .py files exist in the Phase 1 folder
#    (hint: Path(__file__).resolve().parents[1].rglob("*.py")).
# 4) Use Select-String (PowerShell) or grep (Git Bash) to find "TODO" in this file.
# 5) Print the value of the environment variable PATH split into one entry per line.
# ---------------------------------------------------------------------------

print("\nDone. Now try the TODO exercises at the bottom of this file.")
