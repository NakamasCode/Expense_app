import sqlite3
from datetime import datetime

# Connect to SQLite
conn = sqlite3.connect('expenses.db')
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    date TEXT NOT NULL,
    category TEXT,
    amount REAL NOT NULL,
    note TEXT
)
""")
conn.commit()


# FUNCTION TO ADD EXPENSE
def add_expense(name, amount, date, category=None, note=None):
    # Ensure date is in correct format YYYY-MM-DD
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("❌ Invalid date format. Use YYYY-MM-DD.")
        return
    
    cursor.execute("""
        INSERT INTO expenses (name, amount, category, date, note)
        VALUES (?, ?, ?, ?, ?)
    """, (name, amount, category, date, note))
    conn.commit()
    print(f"✅ Expense '{name}' of amount {amount} added successfully!")


# FUNCTION TO VIEW EXPENSES
def view_expenses():
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()
    if not rows:
        print("No expenses found.")
        return
    
    print(f"{'ID':<5} {'Name':<20} {'Amount':<10} {'Category':<15} {'Date':<12} {'Note'}")
    print("-" * 80)
    for row in rows: 
        id, name, date, category, amount, note = row
        print(f"{id:<5} {name:<20} {amount:<10.2f} {category or '-':<15} {date:<12} {note or '-'}")


# FUNCTION TO GET TOTAL AMOUNT SPENT
def get_total():
    cursor.execute("SELECT SUM(amount) FROM expenses")
    total = cursor.fetchone()[0]
    total = total if total is not None else 0
    print(f"\n💰 Total amount spent: {total:.2f}")


# EXAMPLE USAGE
name = input("Enter expense name: ").strip()
amount = float(input("Enter amount spent: ").strip())
date = input("Enter date (YYYY-MM-DD): ").strip()
category = input("Enter category name (optional): ").strip() or None
note = input("Enter note (optional): ").strip() or None

add_expense(name, amount, date, category, note)
view_expenses()
get_total()
