"""expenses.py: reading, checking, saving and adding up expenses.

An expense is a dictionary with four keys, the same as the four columns of the CSV file:
    {'date': '2026-08-01', 'category': 'Bills', 'amount': 1580.0, 'note': 'Gas cylinder'}
Dates are kept as text in the form YYYY-MM-DD: it sorts in date order, and date[:7] is the month.

Done for you: the categories, the fixes for misspelt categories, check_row() and copy_key().
Yours: TODO 1 to TODO 6. Run "python check.py" after each one.
"""
from __future__ import annotations

import csv
import math
from datetime import datetime
from pathlib import Path

FIELDS = ['date', 'category', 'amount', 'note']        # the columns of every expenses file, in this order

CATEGORIES = ['Bills', 'Entertainment', 'Food', 'Groceries', 'Health', 'Rent', 'Shopping', 'Travel']

# Spellings found in the messy practice file, and the category each one means. Keys are lowercase.
CATEGORY_FIXES = {
    'bill': 'Bills', 'utilities': 'Bills',
    'entertainmnt': 'Entertainment',
    'fod': 'Food',
    'grocery': 'Groceries', 'grocries': 'Groceries',
    'medical': 'Health',
    'shoping': 'Shopping',
    'transport': 'Travel', 'travl': 'Travel',
}

DATE_FORMATS = ['%Y-%m-%d', '%d/%m/%Y', '%d %b %Y']      # 2026-08-05, 05/08/2026 (day first), 5 Aug 2026


# ------------------------------------------------------------------------------ TODO 1: amounts
def parse_amount(text: str) -> float:
    original = (text or "").strip()

    if not original:
        raise ValueError("amount is blank")

    value = original.replace(",", "").strip()

    if value.lower().startswith("inr"):
        value = value[3:].strip()
    elif value.lower().startswith("rs"):
        value = value[2:].strip()
        if value.startswith("."):
            value = value[1:].strip()

    try:
        amount = float(value)
    except ValueError:
        raise ValueError(f"amount '{original}' is not a number")

    if not math.isfinite(amount) or amount <= 0:
        raise ValueError("amount must be more than 0")

    return amount

   
    

    

# ------------------------------------------------------------------------------ TODO 2: dates
def parse_date(text: str) -> str:
    text = (text or "").strip()

    for date_format in DATE_FORMATS:
        try:
            date = datetime.strptime(text, date_format)
            return date.strftime("%Y-%m-%d")
        except ValueError:
            continue

    raise ValueError(f"date '{text}' is not a date in a known format")

# ------------------------------------------------------------------------------ TODO 3: categories
def clean_category(text: str) -> str:
    category = (text or "").strip().title()

    if category in CATEGORIES:
        return category

    fixed = CATEGORY_FIXES.get(category.lower())

    if fixed:
        return fixed

    raise ValueError(f"unknown category '{text}'")


def check_row(row: dict) -> dict:
    """One row as csv.DictReader gives it (every value is text) -> a clean expense. Done for you.
    The first problem found raises ValueError, so a row is either fully clean or not used at all."""
    return {'date': parse_date(row.get('date')),
            'category': clean_category(row.get('category')),
            'amount': parse_amount(row.get('amount')),
            'note': (row.get('note') or '').strip()}


def copy_key(expense: dict) -> tuple:
    """What makes two expenses the same: date, category, amount and note. Done for you."""
    return expense['date'], expense['category'], round(expense['amount'], 2), expense['note'].lower()


# ------------------------------------------------------------------------------ TODO 4: the expenses file
def save_expense(path, expense):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    file_exists = path.exists() and path.stat().st_size > 0

    with path.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)

        if not file_exists:
            writer.writeheader()

        row = expense.copy()
        row['amount'] = f"{expense['amount']:.2f}"
        writer.writerow(row)

def load_expenses(path):
    path = Path(path)

    if not path.exists():
        return []

    expenses = []

    with path.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            expense = check_row(row)
            expenses.append(expense)

    return expenses


# ------------------------------------------------------------------------------ TODO 5: totals
def totals_by_category(expenses):
    totals = {}

    for expense in expenses:
        category = expense['category']
        amount = expense['amount']

        totals[category] = round(totals.get(category, 0) + amount, 2)

    return dict(sorted(totals.items(), key=lambda item: item[1], reverse=True))


def totals_by_month(expenses):
    totals = {}

    for expense in expenses:
        month = expense['date'][:7]
        amount = expense['amount']

        totals[month] = totals.get(month, 0) + amount

    return dict(sorted(totals.items()))


# ------------------------------------------------------------------------------ TODO 6: importing a messy file
def import_rows(path: Path, existing: list[dict]) -> tuple[list[dict], list[tuple[int, str]]]:
    new = []
    skipped = []

    seen = set()

    for expense in existing:
        seen.add(copy_key(expense))

    path = Path(path)

    with path.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for line_number, row in enumerate(reader, start=2):
            try:
                expense = check_row(row)
            except ValueError as error:
                skipped.append((line_number, str(error)))
                continue

            key = copy_key(expense)

            if key in seen:
                reason = (
                    "already in the expenses file"
                    if any(copy_key(item) == key for item in existing)
                    else "copy of an earlier row"
                )
                skipped.append((line_number, reason))
                continue

            new.append(expense)
            seen.add(key)

    return new, skipped
