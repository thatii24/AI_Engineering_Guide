# Project 02 - Dataset analysis notebook

## Goal

Analyse a small real-style dataset from start to finish: load it, inspect it, clean missing and messy values, explore it with summaries and charts, and write down conclusions. This practises pandas, numpy, matplotlib and notebooks in VS Code.

## Dataset

study_sessions.csv - 120 fictional study sessions of students following a course:
student_id, date, topic, hours, quiz_score, device, city

It deliberately contains problems you will meet in real data:
- missing values in hours and quiz_score
- a few duplicate rows
- inconsistent text such as " python " and "PYTHON"
- numbers stored as text with spaces (hours)

## Requirements

- Load the CSV with pandas and inspect shape, columns, dtypes and missing values.
- Clean the data: strip and normalise text, convert numbers, remove duplicates, fill or drop missing values (and explain the choice).
- Explore: summary statistics, averages per topic, sessions per device, trend over time, relationship between hours and quiz score.
- Create at least three charts and save them as PNG files.
- Write 3-5 conclusions supported by the numbers.

## Files

- study_sessions.csv - the dataset.
- analysis.py - complete analysis script; writes cleaned_study_sessions.csv, summary_by_topic.csv and charts into ./output.
- dataset_analysis.ipynb - the same analysis as a notebook, one step per cell, ready to open in VS Code.
- make_dataset.py - regenerates study_sessions.csv (seeded, so the result is the same).

## How to run

Script:

    python analysis.py

Notebook: open dataset_analysis.ipynb in VS Code, install the "Jupyter" extension if asked, select the Python 3.14 kernel and run the cells with Shift+Enter. The notebook needs the ipykernel package (pip install ipykernel notebook). If Jupyter is not installed, analysis.py gives the same results without it.

Regenerate the data if you change or delete it:

    python make_dataset.py

## Milestones

1. Load the data and print df.head(), df.info(), df.describe().
2. Count missing values and duplicates.
3. Clean text columns and convert hours to numbers.
4. Handle missing values.
5. Group by topic and device.
6. Plot a histogram, a bar chart and a scatter plot.
7. Write conclusions in markdown.

## Stretch goals

- Add a column "week" and plot total study hours per week.
- Find outliers in hours with the IQR rule.
- Compare quiz scores of students who study on a laptop vs a phone.
- Try the same analysis on a public dataset (for example from Kaggle) and write a short report.
- Turn the analysis into functions so it can run on a new CSV with one command.
