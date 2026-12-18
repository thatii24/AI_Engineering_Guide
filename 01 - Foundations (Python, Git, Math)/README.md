# AI Engineering Roadmap: My Study Guide

This repo tracks my journey from beginner to AI engineer. It follows a 9-phase roadmap, and each phase has a folder with topic notes, practice code and hands-on projects.

## Phases
1. Foundations (Python, Git, Math)
2. Classical Machine Learning
3. Deep Learning with PyTorch
4. Transformers and LLMs
5. Building LLM Apps (prompting, RAG, agents, MCP)
6. Evals and Safety
7. Fine-tuning
8. Deployment and LLMOps
9. Specialisation and Portfolio

## How I use it
- `notes.md` in each topic folder holds what I learn
- `projects/` holds the code I build for each phase
- Each phase README has the goals, a skills checklist and resources

## Tools
Python · Git · VS Code · PyTorch · Jupyter

## Progress
- [x] Phase 1: Foundations (in progress)
- [ ] Phase 2: Classical ML
- [ ] Phase 3: Deep Learning
- [ ] Phase 4: Transformers and LLMs
- [ ] Phase 5: LLM Apps
- [ ] Phase 6: Evals and Safety
- [ ] Phase 7: Fine-tuning
- [ ] Phase 8: Deployment and LLMOps
- [ ] Phase 9: Specialisation and Portfolio

Started: November 2026 · Pace: 10–15 hours a week

---

## Phase 1 Folder Summary

This folder (`01 - Foundations (Python, Git, Math)`) contains five numbered topic folders and a `projects/` folder with two hands-on projects.

### Topic Folders
Each topic folder includes a `notes.md` study guide (concepts, examples, pitfalls, and self-check questions) plus runnable practice work:

1. **`01 - Python basics/`** — Syntax, types, collections, functions, classes, files, virtual environments, and a Python vs Java guide. Includes `01_python_basics.py` and `practice_python_basics.py` (with 6 TODO exercises).
2. **`02 - Data work with pandas and numpy/`** — Arrays, vectorization, DataFrames, filtering, grouping, and plotting. Includes `practice_pandas_numpy.py` (saves sample CSVs and charts to `practice_output/`).
3. **`03 - Git and GitHub/`** — Commits, branching, merging, conflicts, and GitHub workflows. Includes `git_practice.md` and `git_practice_demo.py` (runs a safe temporary repo demo).
4. **`04 - Windows command line/`** — PowerShell and Windows terminal essentials. Includes `command_line_cheatsheet.md` and `practice_command_line.py`.
5. **`05 - Math essentials/`** — Linear algebra, gradient descent, probability, Bayes' theorem, and statistics. Includes `practice_math.py` (saves plots to `practice_output/`).

### Projects (`projects/`)
1. **`projects/01 - Python CLI tool/`** — A JSON-backed study-session tracker (`study_tracker.py`) with `add`, `list`, `summary`, `delete`, and `demo` commands, plus `README.md`, `sample_sessions.json`, and unit tests (`test_study_tracker.py`).
2. **`projects/02 - Dataset analysis notebook/`** — Data cleaning and analysis on messy study-session data (`study_sessions.csv`), with `README.md`, `analysis.py`, `dataset_analysis.ipynb`, and `make_dataset.py` to regenerate the sample dataset.

### How to Run
From `01 - Foundations (Python, Git, Math)` in PowerShell:

```powershell
# Topic practice scripts
python "01 - Python basics\01_python_basics.py"
python "01 - Python basics\practice_python_basics.py"
python "02 - Data work with pandas and numpy\practice_pandas_numpy.py"
python "03 - Git and GitHub\git_practice_demo.py"
python "04 - Windows command line\practice_command_line.py"
python "05 - Math essentials\practice_math.py"

# Project 1: Study Tracker CLI
cd "projects\01 - Python CLI tool"
python study_tracker.py --help
python study_tracker.py demo
python study_tracker.py --data sample_sessions.json summary
python test_study_tracker.py

# Project 2: Dataset Analysis
cd "..\02 - Dataset analysis notebook"
python analysis.py
```

To run `dataset_analysis.ipynb` inside VS Code, install Jupyter support first with `pip install ipykernel notebook` and the VS Code Jupyter extension.
