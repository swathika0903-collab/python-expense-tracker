# Expense Tracker

A menu-driven Python expense tracker that saves expenses in a CSV file, displays spending totals by category and month, and imports messy CSV data while reporting invalid and duplicate rows.

**Built for:** Workora Python Development – Task 2 (Expense Tracker with CSV Files)

## What it does

- Adds expenses with date, category, amount and note.
- Saves expenses permanently using CSV files.
- Loads previously saved expenses when the program starts.
- Displays totals by category and month.
- Accepts different date and amount formats.
- Corrects common category spelling mistakes.
- Imports messy CSV files and reports skipped rows with reasons.
- Detects duplicate expenses.

## How to run

1. Install Python 3.10 or newer.
2. Import the practice file:

   `python tracker.py --import data/python_expenses_messy_v1.csv`

3. View spending totals:

   `python tracker.py --totals`

4. Open the interactive menu:

   `python tracker.py`

5. Run the test checks:

   `python check.py`

## How I checked it

- Ran `python check.py` and successfully passed all 15 checks.
- Tested the interactive menu, including viewing recent expenses and totals by category and month.
- Tested importing the same CSV again to verify duplicate detection.

## Screenshots

### Interactive Expense Tracker Menu

![Interactive Menu](screenshot-menu.png)

### Expense Totals by Category and Month

![Expense Totals](screenshot.png)

## Sample Data

The practice CSV file contained 237 rows.

- **217 rows imported successfully.**
- **20 rows skipped.**

Reasons for skipping:

- 11 rows had blank amounts.
- 5 rows contained invalid `N/A` amounts.
- 4 rows were duplicate entries.

The imported expenses are saved in `expenses.csv`.

## What This Project Taught Me

Through this project, I learned how to work with CSV files in Python, validate user input, handle dates and amounts, and organize data using functions. Identifying invalid and duplicate records was challenging, but it helped me understand file handling and error handling better. I also learned how to test a Python project using automated checks and manual testing.