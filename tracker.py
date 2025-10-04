# import library
import sqlite3

# connect to sqlite(creates the database if it doesnt exist)
conn = sqlite3.connect('expenses.db')
cursor = conn.cursor()

# create a table
cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            category TEXT NOT NULL,
            amount REAL NOT NULL,
            note TEXT NOT NULL
        )        
               """)

# commit and close
conn.commit()
conn.close()

# # CREATE FUNCTION TO ADD expense
# def add_expense(amount, category, date, note=""){
    
# }


# # vieew the expense added
# def view_expense(){
    
# }


# # get total amount spent
# def get_total(){
    
# }




