# Phase 1 - Git practice demo
# Run with: python git_practice_demo.py
#
# Runs a complete Git workflow (init, commits, branch, merge, conflict, resolve, log)
# inside a temporary folder. It never touches your real repositories and deletes
# the temporary folder at the end. Needs git on PATH.

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def git(repo, *args, check=True):
    result = subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True,
                            encoding="utf-8", errors="replace")
    shown = "git " + " ".join(args)
    print(f"\n$ {shown}")
    out = (result.stdout + result.stderr).strip()
    if out:
        print(out)
    if check and result.returncode != 0:
        raise RuntimeError(f"Command failed: {shown}")
    return result


def write(repo, name, text):
    (Path(repo) / name).write_text(text, encoding="utf-8")
    print(f"\n(wrote {name})")


def step(title):
    print("\n" + "=" * 60 + f"\n{title}\n" + "=" * 60)


def main():
    if shutil.which("git") is None:
        print("git was not found on PATH. Install Git for Windows first.")
        return 1

    repo = tempfile.mkdtemp(prefix="git_practice_")
    try:
        print("Temporary practice repo:", repo)

        step("1. Initialise")
        git(repo, "init", "-b", "main")
        # Local identity only for this temporary repo; global config is untouched.
        git(repo, "config", "user.name", "Practice User")
        git(repo, "config", "user.email", "practice@example.com")

        step("2. First commits")
        write(repo, "README.md", "# My Git practice\n")
        write(repo, ".gitignore", ".venv/\n__pycache__/\n")
        git(repo, "status", "--short")
        git(repo, "add", "README.md", ".gitignore")
        git(repo, "commit", "-m", "Add README and gitignore")
        write(repo, "README.md", "# My Git practice\n\nLearning branches.\n")
        git(repo, "diff")
        git(repo, "add", "README.md")
        git(repo, "commit", "-m", "Describe the repo")

        step("3. Branch and merge")
        git(repo, "switch", "-c", "feature/notes")
        write(repo, "notes.md", "Git tracks snapshots of your project.\n")
        git(repo, "add", "notes.md")
        git(repo, "commit", "-m", "Add notes")
        git(repo, "switch", "main")
        print("notes.md on main before merge:", (Path(repo) / "notes.md").exists())
        git(repo, "merge", "feature/notes")
        print("notes.md on main after merge:", (Path(repo) / "notes.md").exists())
        git(repo, "branch", "-d", "feature/notes")

        step("4. Merge conflict on purpose")
        git(repo, "switch", "-c", "branch-a")
        write(repo, "config.txt", "Colour: blue\n")
        git(repo, "add", "config.txt")
        git(repo, "commit", "-m", "Set colour blue")
        git(repo, "switch", "main")
        write(repo, "config.txt", "Colour: red\n")
        git(repo, "add", "config.txt")
        git(repo, "commit", "-m", "Set colour red")
        conflict = git(repo, "merge", "branch-a", check=False)
        print("merge exit code:", conflict.returncode, "(non-zero means conflict, as expected)")
        print("\nconfig.txt with conflict markers:")
        print((Path(repo) / "config.txt").read_text(encoding="utf-8"))

        step("5. Resolve the conflict")
        write(repo, "config.txt", "Colour: blue (chosen during conflict resolution)\n")
        git(repo, "add", "config.txt")
        git(repo, "commit", "-m", "Resolve colour conflict")
        git(repo, "branch", "-d", "branch-a")

        step("6. Undo an edit with restore")
        write(repo, "README.md", "oops, accidental change\n")
        git(repo, "restore", "README.md")
        print("README.md after restore:")
        print((Path(repo) / "README.md").read_text(encoding="utf-8"))

        step("7. History")
        git(repo, "log", "--oneline", "--graph", "--all")
        git(repo, "status")
    finally:
        shutil.rmtree(repo, ignore_errors=True)
        print("\nCleaned up temporary folder:", repo)

    print("\nDemo finished. Now repeat the steps yourself with git_practice.md.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
