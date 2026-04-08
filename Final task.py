# ---------------- SMART EXPENSE MANAGEMENT SYSTEM ----------------

import mysql.connector
from functools import reduce
from abc import ABC, abstractmethod

# ---------------- DATABASE Integration ---------------------

def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="ranjith471",
        database="Expense_Management"
    )

# ---------------- ABSTRACT CLASS ----------------

class Person(ABC):
    @abstractmethod
    def get_details(self):
        pass

# ---------------- USER Creation --------------------

class User(Person):
    def __init__(self):
        self.__name = None

    def create_user(self):
        name = input("Enter User Name: ")
        self.__name = name
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO users(name) VALUES(%s)", (name,))
        conn.commit()
        print(" User Added")

    def get_details(self):
        return self.__name

# ---------------- ADD Expenses Via Inputs ----------------

class Expense(User):

    def add_expense(self):
        user_id = int(input("Enter User ID: "))
        amount = float(input("Enter Amount: "))
        category = input("Enter Category (Food/Travel/shopping/etc): ")
        desc = input("Enter Description: ")
        date = input("Enter Date (YYYY-MM-DD): ")
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO expenses(user_id, amount, category, description, date) VALUES(%s,%s,%s,%s,%s)",
            (user_id, amount, category, desc, date)
        )
        conn.commit()
        print(" Expense Added")

# ---------------- VIEW Expenses Using Joining -----------------------

    def view_expenses(self):
        user_id = int(input("Enter User ID: "))
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT users.name, amount, category, description, date FROM expenses
            JOIN users ON users.user_id = expenses.user_id WHERE users.user_id = %s """, (user_id,))
        
        data = cursor.fetchall()
        print("\n Expenses:")
        for row in data:
            print(row)
        return data

# ---------------- Filter Expenses by Category ------------------------
    
    # ----Category------
    def filter_category(self, data):
        cat = input("Enter category to filter: ")
        result = list(filter(lambda x: x[2] == cat, data))
        print(result)

    #----Date------
    def filter_date(self, data):
        date = input("Enter date (YYYY-MM-DD): ")
        result = [x for x in data if str(x[4]) == date]
        print(result)

# -------- Total Expense Calculator using Map & Reduce --------------
    
    def total_expense(self, data):
        amounts = list(map(lambda x: x[1], data))
        total = reduce(lambda x, y: x + y, amounts, 0)
        print(" Total Expense:", total)

# ---------------- Category wise Spending ------------------
    
    def category_wise(self, data):
        categories = {x[2] for x in data}
        result = {c: sum([x[1] for x in data if x[2] == c]) for c in categories}
        print(" Category Wise:", result)

# ---------------- Delete & Update Expenses -------------------------
    
    # --- Update Expense
    def update_expense(self):
        exp_id = int(input("Enter Expense ID: "))
        amount = float(input("Enter New Amount: "))
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE expenses SET amount=%s WHERE exp_id=%s", (amount, exp_id)
        )
        conn.commit()
        print(" Updated")

    # --- Delete Expense
    def delete_expense(self):
        exp_id = int(input("Enter Expense ID: "))
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM expenses WHERE exp_id=%s", (exp_id,))
        conn.commit()
        print(" Deleted")

# ---------------- MONTHLY REPORT ----------------
    
    def monthly_report(self, data):
        report = {}
        for x in data:
            month = str(x[4])[:7]
            report[month] = report.get(month, 0) + x[1]
        print(" Monthly Report:", report)

# ---------------- HIGHEST Expenses -------------------------
    
    def highest_expense(self, data):
        high = reduce(lambda a, b: a if a[1] > b[1] else b, data)
        print(" Highest Expense:", high)

# ---------------- Smart Insight -------------------------
    
    def smart_insight(self, data):
        categories = {x[2] for x in data}
        result = {c: sum([x[1] for x in data if x[2] == c]) for c in categories}
        max_cat = max(result, key=result.get)
        print(f" You are spending too much on {max_cat}")

    
# ---------------- MENU ----------------------------------

def menu():
    exp = Expense()
    while True:
        
        print("------ SMART EXPENSE MENU ------")
        print("1. Create User")
        print("2. Add Expense")
        print("3. View Expenses")
        print("4. Filter by Category")
        print("5. Filter by Date")
        print("6. Total Expense")
        print("7. Category Wise")
        print("8. Monthly Report")
        print("9. Highest Expense")
        print("10. Smart Insight")
        print("11. Update Expense")
        print("12. Delete Expense")
        print("13. Exit")

        option = int(input("Enter option: "))

        if option == 1:
            exp.create_user()

        elif option == 2:
            exp.add_expense()

        elif option == 3:
            data = exp.view_expenses()

        elif option == 4:
            exp.filter_category(data)

        elif option == 5:
            exp.filter_date(data)

        elif option == 6: 
            exp.total_expense(data)

        elif option == 7:
            exp.category_wise(data)

        elif option == 8:
            exp.monthly_report(data)

        elif option == 9:
            exp.highest_expense(data)

        elif option == 10:
            exp.smart_insight(data)

        elif option == 11:
            exp.update_expense()

        elif option == 12:
            exp.delete_expense()

        elif option == 13:
            print("Closing & thank you for using Smart Expense Management System")
            break

        else:
            print("Invalid option...!")

menu()