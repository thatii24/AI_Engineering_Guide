# Windows command line cheat sheet

## Navigation
| PowerShell | Git Bash | Meaning |
| ---------- | -------- | ------- |
| pwd | pwd | show current folder |
| ls | ls -la | list files |
| cd "folder name" | cd "folder name" | enter folder |
| cd .. | cd .. | go up |
| cd ~ | cd ~ | go home |
| code . | code . | open folder in VS Code |

## Files
| PowerShell | Git Bash | Meaning |
| ---------- | -------- | ------- |
| mkdir data | mkdir data | create folder |
| New-Item a.txt | touch a.txt | create file |
| cat a.txt | cat a.txt | print file |
| Copy-Item a.txt b.txt | cp a.txt b.txt | copy |
| Move-Item a.txt b.txt | mv a.txt b.txt | move / rename |
| Remove-Item a.txt | rm a.txt | delete file |
| Remove-Item d -Recurse | rm -r d | delete folder |

## Search and pipes
| PowerShell | Git Bash | Meaning |
| ---------- | -------- | ------- |
| ls -Recurse -Filter *.py | find . -name "*.py" | find files |
| Select-String "text" *.md | grep -n "text" *.md | search text |
| ls \| Sort-Object Length | ls -lS | sort by size |
| ls > list.txt | ls > list.txt | save output |

## Python
    python --version
    python -m pip list
    python -m venv .venv
    .venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    python script.py

## Git
    git status
    git add .
    git commit -m "message"
    git log --oneline
    git push

## Keyboard
- Tab: autocomplete
- Up arrow: last command
- Ctrl + C: stop running command
- Ctrl + L or cls: clear
- Ctrl + backtick: open/close VS Code terminal
