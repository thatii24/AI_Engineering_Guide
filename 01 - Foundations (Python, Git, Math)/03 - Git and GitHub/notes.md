# Git and GitHub

Skill: Git: commits, branches, pull requests, and a GitHub repo

Companion files: git_practice.md (step-by-step guided exercise) and git_practice_demo.py (safe demo in a temporary folder)
Installed on this PC: git 2.56.1. Your roadmap folder is already a Git repo: D:\cursor\Ai road map\Ai road map(G)

## 1. What Git is

Git is a **version control system**. It records snapshots of your project so you can:
- see what changed and when,
- go back to an earlier version,
- work on experiments in branches without breaking the main version,
- collaborate through GitHub.

**Git** is the tool on your computer. **GitHub** is a website that hosts Git repositories and adds pull requests, issues and collaboration.

## 2. The three areas

    Working directory  --git add-->  Staging area  --git commit-->  Repository (history)
         (edit files)                (chosen changes)               (saved snapshots)

    git restore <file>         undo edits in the working directory
    git restore --staged <f>   unstage a file (keeps the edits)

## 3. One-time setup

    git config --global user.name "Thatila Wijayathunga"
    git config --global user.email "you@example.com"
    git config --global init.defaultBranch main
    git config --list

## 4. Starting a repository

    git init                       # new repo in the current folder
    git clone <url>                # copy an existing GitHub repo

## 5. The daily cycle

    git status                     # what changed?
    git diff                       # see unstaged changes line by line
    git diff --staged              # see staged changes
    git add notes.md               # stage one file
    git add .                      # stage everything in this folder and below
    git commit -m "Add Python basics notes"
    git log --oneline              # short history
    git log --oneline --graph --all

A good commit message is short, in the imperative: "Add math practice script", not "stuff" or "changes".

## 6. .gitignore

Files Git should never track:

    .venv/
    __pycache__/
    *.pyc
    .ipynb_checkpoints/
    .env
    practice_output/

Never commit passwords, API keys or tokens.

## 7. Branches

A branch is a movable pointer to a commit. main is the default branch.

    git branch                          # list branches
    git switch -c feature/math-notes    # create and switch (older: git checkout -b)
    git switch main                     # go back
    git merge feature/math-notes        # bring the branch into the current branch
    git branch -d feature/math-notes    # delete a merged branch

### Merge conflicts

A conflict happens when the same lines changed differently on two branches. Git marks them:

    <<<<<<< HEAD
    my version
    =======
    other version
    >>>>>>> feature/math-notes

Fix: edit the file to keep the right content, delete the markers, then git add <file> and git commit. To give up: git merge --abort.

## 8. Working with GitHub (remotes)

    git remote -v
    git remote add origin https://github.com/<user>/<repo>.git
    git push -u origin main        # first push; later just: git push
    git pull                       # fetch + merge changes from GitHub
    git fetch                      # download changes without merging

## 9. Pull requests (PRs)

A pull request asks to merge one branch into another on GitHub, so changes can be reviewed.

1. git switch -c feature/update-readme
2. Make changes, commit.
3. git push -u origin feature/update-readme
4. On GitHub click "Compare & pull request", write a description, create it.
5. Review, discuss, then "Merge pull request".
6. Locally: git switch main && git pull

## 10. Undoing things safely

    git restore <file>                 # discard uncommitted edits to a file
    git commit --amend -m "New msg"    # fix the last commit (only if not pushed)
    git revert <commit>                # new commit that undoes an old one (safe for shared history)
    git stash / git stash pop          # shelve and restore uncommitted work

Avoid git reset --hard unless you are sure; it deletes uncommitted work.

## 11. Typical workflow for this study repo

    git status
    git add "01 - Foundations (Python, Git, Math)"
    git commit -m "Fill Phase 1 study notes and practice files"
    git push

## Common pitfalls

- Committing the .venv folder: add it to .gitignore first. If already committed: git rm -r --cached .venv
- Forgetting git add before git commit (nothing to commit, or changes not staged).
- Working on main for experiments; use a branch.
- Pushing rejected because GitHub has newer commits: run git pull first, resolve conflicts, then push.
- Spaces in folder names: quote paths, e.g. git add "01 - Foundations (Python, Git, Math)".

## Self-check questions

1. What is the difference between git add and git commit?
2. What does git status tell you?
3. How do you create a branch, switch to it, and merge it back into main?
4. What causes a merge conflict and how do you resolve one?
5. What is the difference between git fetch and git pull?
6. Why should .venv/ and .env be in .gitignore?

## What I learned

- 

## Questions

- 

## Resources I used

- Pro Git book (free): https://git-scm.com/book/en/v2
- GitHub Skills: https://skills.github.com/
- 

## Next steps

- Do the guided exercise in git_practice.md in a practice folder (not in this repo).
- Run git_practice_demo.py to watch the commands in action.
