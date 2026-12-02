# Upstart Interns - Task 02: Expense Tracker

## Project overview
A simple command-line Python application for recording daily expenses. Each expense is stored as a dictionary containing a date, category, and amount. The program validates the date and amount before saving and exports all records to a CSV file.

## Requirements covered
- Stores expense rows as dictionaries.
- Records date, category, and amount.
- Calculates total spending by category.
- Checks the date and amount before saving.
- Writes expense records to `expenses.csv`, which can be opened in Excel or another spreadsheet program.

## Requirements
- Python 3.8 or later
- No external Python packages required.

## How to run
Open a terminal in this project folder and run:

**Windows**
```bash
py expense_tracker.py
```

**macOS / Linux**
```bash
python3 expense_tracker.py
```

## Menu options
1. Add expense
2. View all expenses
3. Show totals by category
4. Save and exit

## CSV format
The generated `expenses.csv` file contains these columns:

```csv
date,category,amount
2026-12-01,Food,150.00
2026-12-01,Travel,60.00
```

The application creates or updates this file in the current project folder.

## Validation
- Date must be a valid calendar date in `YYYY-MM-DD` format.
- Category cannot be blank.
- Amount must be a number greater than zero.
- Invalid details are rejected and are not saved.

## Project structure
```text
Upstart_Expense_Tracker/
├── expense_tracker.py
├── expenses.csv
├── README.md
├── sample_output.txt
└── .gitignore
```

## Note
The included `expenses.csv` and `sample_output.txt` are demonstration data/output. Run the program to create your own expense records.
