# ATM Management System (SQLite - Safe Version)

import sqlite3

con = sqlite3.connect("atm.db")
cur = con.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS customers(
    acc_no INTEGER PRIMARY KEY,
    name TEXT,
    pin INTEGER,
    balance INTEGER
)
""")

# Add customer
def add_customer():
    try:
        acc = int(input("Account No: "))
        name = input("Name: ")
        pin = int(input("PIN: "))
        balance = int(input("Initial Balance: "))

        cur.execute("INSERT INTO customers VALUES (?,?,?,?)",(acc,name,pin,balance))
        con.commit()

        print("✅ Customer added successfully")

    except Exception as e:
        print("⚠️ Error:", e)


# View customers
def view_customers():
    cur.execute("SELECT acc_no,name,balance FROM customers")
    data = cur.fetchall()

    if data:
        for row in data:
            print(row)
    else:
        print("No customers found")


# Deposit money
def deposit(acc):
    try:
        amount = int(input("Deposit amount: "))

        if amount <= 0:
            print("⚠️ Enter valid amount")
            return

        cur.execute("UPDATE customers SET balance = balance + ? WHERE acc_no=?",(amount,acc))
        con.commit()

        cur.execute("SELECT balance FROM customers WHERE acc_no=?",(acc,))
        print("✅ Updated Balance:",cur.fetchone()[0])

    except:
        print("⚠️ Invalid amount entered")


# Withdraw money
def withdraw(acc):
    try:
        amount = int(input("Withdraw amount: "))

        cur.execute("SELECT balance FROM customers WHERE acc_no=?",(acc,))
        balance = cur.fetchone()[0]

        if amount <= balance:
            cur.execute("UPDATE customers SET balance = balance - ? WHERE acc_no=?",(amount,acc))
            con.commit()

            cur.execute("SELECT balance FROM customers WHERE acc_no=?",(acc,))
            print("💰 Cash collected")
            print("Remaining Balance:",cur.fetchone()[0])

        else:
            print("⚠️ Insufficient balance")

    except:
        print("⚠️ Invalid input")


# Delete customer
def delete_customer():
    try:
        acc = int(input("Account No: "))

        cur.execute("DELETE FROM customers WHERE acc_no=?",(acc,))
        con.commit()

        print("Customer deleted")

    except:
        print("⚠️ Invalid account number")


# Login system
def login():
    try:
        acc = int(input("Account No: "))
        pin = int(input("PIN: "))

        cur.execute("SELECT * FROM customers WHERE acc_no=? AND pin=?",(acc,pin))
        data = cur.fetchone()

        if data:

            while True:
                print("\n1.Check Balance 2.Deposit 3.Withdraw 4.Logout")
                ch = input("Choose: ")

                if ch == "1":
                    cur.execute("SELECT balance FROM customers WHERE acc_no=?",(acc,))
                    print("Balance:",cur.fetchone()[0])

                elif ch == "2":
                    deposit(acc)

                elif ch == "3":
                    withdraw(acc)

                elif ch == "4":
                    break

                else:
                    print("⚠️ Invalid choice")

        else:
            print("❌ Wrong account or PIN")

    except:
        print("⚠️ Invalid input")


# Main menu
while True:

    print("\n1.Add Customer 2.View Customers 3.Login 4.Delete Customer 5.Exit")

    ch = input("Choose: ")

    if ch == "1":
        add_customer()

    elif ch == "2":
        view_customers()

    elif ch == "3":
        login()

    elif ch == "4":
        delete_customer()

    elif ch == "5":
        break

    else:
        print("⚠️ Invalid choice")

con.close()