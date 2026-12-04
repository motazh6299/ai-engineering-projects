# Expense Tracker

A command-line app for tracking daily expenses. You can add what you spend, list your expenses, and see the total and your biggest expense. Everything is saved to a file, so your data is still there the next time you open the app.

This is my first Python project, built while learning to become an AI engineer.

## Features

- Add an expense with a name and an amount (decimals work, like `3.5`)
- Show all expenses
- Show the total
- Show the biggest expense
- Save everything to `expenses.txt`
- Handle mistakes: a wrong amount or a missing file won't crash the app

## How to run

You need [Python 3](https://www.python.org/downloads/).

```bash
git clone https://github.com/motazh6299/ai-engineering-projects.git
cd ai-engineering-projects/expense-tracker
python3 expense_tracker.py
```

On Windows, use `py expense_tracker.py` instead.

## Example

```text
1. Add expense
2. Show expenses
3. Show total
4. Show biggest
5. Quit
Choose: 1
Name: coffee
Amount: 3.5
Saved!
Choose: 1
Name: lunch
Amount: 12
Saved!
Choose: 2
coffee: 3.5
lunch: 12.0
Choose: 3
Total: 15.50
Choose: 4
Biggest: 12.00
Choose: 5
Bye!
```

## What I learned

- Loops (`while True`, `for`) and building a menu
- Writing functions
- Reading and writing files
- Handling errors with `try` / `except`
- Working with decimals (`float`) and showing money with 2 decimals (`:.2f`)
