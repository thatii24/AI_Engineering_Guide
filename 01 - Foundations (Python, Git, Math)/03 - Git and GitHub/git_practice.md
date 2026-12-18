# Git practice guide

A hands-on exercise. Do it in a **separate practice folder** so your study repo stays clean.
If you prefer to watch first, run: python git_practice_demo.py (it does all of this in a temporary folder and deletes it afterwards).

## Part 1 - Create a practice repo

    cd D:\cursor
    mkdir git-practice
    cd git-practice
    git init
    git status

TODO: note what git status says about the branch and commits.

## Part 2 - First commits

    echo "# My Git practice" > README.md
    git status
    git add README.md
    git status
    git commit -m "Add README"
    echo ".venv/" > .gitignore
    git add .gitignore
    git commit -m "Add gitignore"
    git log --oneline

TODO: change README.md, then run git diff before staging. What do the + and - lines mean?

## Part 3 - Branches

    git switch -c feature/notes
    echo "Git tracks snapshots." > notes.md
    git add notes.md
    git commit -m "Add notes"
    git switch main
    dir                      # notes.md is gone on main!
    git merge feature/notes
    dir                      # notes.md is back
    git log --oneline --graph --all
    git branch -d feature/notes

## Part 4 - A merge conflict (on purpose)

    git switch -c branch-a
    echo "Colour: blue" > config.txt
    git add config.txt
    git commit -m "Set colour blue"
    git switch main
    echo "Colour: red" > config.txt
    git add config.txt
    git commit -m "Set colour red"
    git merge branch-a       # CONFLICT

TODO: open config.txt, choose one line (or combine), remove <<<<<<<, =======, >>>>>>>, then:

    git add config.txt
    git commit -m "Resolve colour conflict"
    git log --oneline --graph --all

## Part 5 - Undo

    echo "oops" >> README.md
    git restore README.md        # undo the edit
    git stash                    # shelve uncommitted work (if any)
    git stash pop

## Part 6 - Connect to GitHub (optional)

1. Create an empty repo on GitHub (no README).
2. Then:

    git remote add origin https://github.com/<your-username>/git-practice.git
    git branch -M main
    git push -u origin main

## Part 7 - Pull request flow (optional)

    git switch -c feature/readme-update
    echo "Practice finished." >> README.md
    git add README.md
    git commit -m "Update README"
    git push -u origin feature/readme-update

Open the pull request on GitHub, merge it, then:

    git switch main
    git pull

## Checklist

- [ ] Initialised a repo and made two commits
- [ ] Used git status, git diff and git log
- [ ] Created, merged and deleted a branch
- [ ] Resolved a merge conflict
- [ ] Restored a file
- [ ] Pushed to GitHub (optional)
- [ ] Opened and merged a pull request (optional)

When finished you can delete the git-practice folder.
