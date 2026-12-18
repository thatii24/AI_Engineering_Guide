# Windows command line

Skill: Command line comfort on Windows, with PowerShell or Git Bash

Companion files: command_line_cheatsheet.md and practice_command_line.py
Open a terminal in VS Code with Ctrl + backtick, or Terminal > New Terminal.

## 1. Which shell?

| Shell | Where | Notes |
| ----- | ----- | ----- |
| PowerShell | Built into Windows, default in VS Code | Object-based, modern, recommended |
| Command Prompt (cmd) | Built into Windows | Older, simpler syntax |
| Git Bash | Installed with Git | Linux-style commands (ls, cp, rm), handy for tutorials |

Most AI/ML tutorials use Linux commands. Git Bash lets you follow them almost unchanged; PowerShell accepts some of the same names as aliases (ls, cd, cat) but they are different commands underneath.

## 2. Where am I, what's here?

PowerShell:

    Get-Location          # or: pwd
    Get-ChildItem         # or: ls, dir
    Get-ChildItem -Force  # include hidden files like .git
    Get-ChildItem -Recurse -Filter *.py

Git Bash:

    pwd
    ls
    ls -la

## 3. Moving around

    cd "D:\cursor\Ai road map"    # quote paths with spaces
    cd ..                         # up one level
    cd ~                          # home folder (C:\Users\thati)
    cd D:\                        # change drive
    Tab                           # autocomplete file and folder names
    Up / Down arrows              # previous / next command

## 4. Files and folders

| Task | PowerShell | Git Bash / Linux |
| ---- | ---------- | ---------------- |
| Make folder | mkdir notes | mkdir notes |
| New empty file | New-Item notes.md | touch notes.md |
| Show file | Get-Content notes.md (cat) | cat notes.md |
| Copy | Copy-Item a.txt b.txt | cp a.txt b.txt |
| Move / rename | Move-Item a.txt sub\a.txt | mv a.txt sub/a.txt |
| Delete file | Remove-Item a.txt | rm a.txt |
| Delete folder | Remove-Item folder -Recurse | rm -r folder |
| Open in VS Code | code . | code . |

Deleted files from the terminal do **not** go to the Recycle Bin.

## 5. Paths

- Absolute: D:\cursor\Ai road map\README.md
- Relative: ..\projects\README.md
- . = current folder, .. = parent folder, ~ = home folder
- Windows uses backslash \ ; Git Bash and Python accept forward slash /.
- In Python prefer pathlib so paths work on every OS:

    from pathlib import Path
    p = Path.home() / "Documents" / "notes.md"

## 6. Searching

    Get-ChildItem -Recurse -Filter *.md
    Select-String -Path *.md -Pattern "numpy"      # like grep
    # Git Bash:
    grep -rn "numpy" .

## 7. Piping and redirection

The pipe | sends the output of one command into the next.

    Get-ChildItem | Sort-Object Length
    Get-ChildItem -Recurse -Filter *.py | Measure-Object
    Get-Content log.txt | Select-Object -Last 20
    Get-ChildItem > files.txt          # write output to a file
    Get-ChildItem >> files.txt         # append

## 8. Python from the terminal

    python --version
    python script.py
    python script.py --help
    python -m pip list
    python -m venv .venv
    .venv\Scripts\Activate.ps1
    python -c "import numpy; print(numpy.__version__)"

If "python" is not recognised, try py --version.

## 9. Environment variables

    $env:MY_KEY = "value"        # PowerShell, current session only
    $env:PATH                    # show PATH
    # Git Bash:
    export MY_KEY=value
    echo $MY_KEY

Keep secrets in a .env file that is listed in .gitignore, never in code.

## 10. Useful extras

    cls                          # clear screen (Git Bash: clear)
    history                      # previous commands
    Get-Command python           # where is a command?
    Get-Help Get-ChildItem       # help
    Ctrl + C                     # stop a running program

## Common pitfalls

- Paths with spaces must be quoted: cd "Ai road map".
- PowerShell execution policy blocking Activate.ps1: Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
- Remove-Item deletes permanently; double-check the path first.
- Running a script from the wrong folder: relative paths are relative to the current folder, not the script's folder.
- Mixing cmd syntax (%VAR%) with PowerShell syntax ($env:VAR).

## Self-check questions

1. How do you list hidden files in PowerShell?
2. What does the pipe | do? Give an example.
3. How do you go to the parent folder and then into another folder?
4. What is the difference between an absolute and a relative path?
5. How do you create and activate a virtual environment from PowerShell?
6. Which command shows where the python executable is?

## What I learned

- 

## Questions

- 

## Resources I used

- Microsoft PowerShell docs: https://learn.microsoft.com/powershell/
- 

## Next steps

- Try every command in command_line_cheatsheet.md.
- Run practice_command_line.py.
