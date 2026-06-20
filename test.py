# Insecure Employee Management System
# WARNING: This code intentionally contains security vulnerabilities
# for educational purposes only.

import os
import sqlite3


class EmployeeManagementSystem:

    def __init__(self):
        self.conn = sqlite3.connect("employees.db")
        self.cursor = self.conn.cursor()

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                id INTEGER PRIMARY KEY,
                name TEXT,
                department TEXT,
                salary INTEGER
            )
        """)
        self.conn.commit()

    def add_employee(self):
        print("\n=== Add Employee ===")

        name = input("Employee Name: ")
        department = input("Department: ")
        salary = input("Salary: ")

        # --------------------------------------------------
        # CODE SMELL / VULNERABILITY #1:
        # Constructing SQL Statement Upon User Input
        # (SQL Injection)
        # --------------------------------------------------
        query = (
            "INSERT INTO employees(name, department, salary) "
            "VALUES ('" + name + "', '" + department + "', " + salary + ")"
        )

        try:
            self.cursor.execute(query)
            self.conn.commit()
            print("Employee added successfully.")
        except Exception as e:
            print("Database Error:", e)

    def search_employee(self):
        print("\n=== Search Employee ===")

        name = input("Enter employee name: ")

        # --------------------------------------------------
        # CODE SMELL / VULNERABILITY #1:
        # Constructing SQL Statement Upon User Input
        # (SQL Injection)
        # --------------------------------------------------
        query = (
            "SELECT * FROM employees WHERE name = '"
            + name +
            "'"
        )

        try:
            self.cursor.execute(query)
            records = self.cursor.fetchall()

            if records:
                for record in records:
                    print(record)
            else:
                print("No employee found.")

        except Exception as e:
            print("Error:", e)

    def backup_database(self):
        print("\n=== Database Backup ===")

        backup_name = input("Enter backup file name: ")

        # --------------------------------------------------
        # CODE SMELL / VULNERABILITY #2:
        # Command Injection
        # --------------------------------------------------
        command = "cp employees.db backups/" + backup_name

        print("Executing:", command)

        try:
            os.system(command)
            print("Backup completed.")
        except Exception as e:
            print("Backup failed:", e)

    def restore_database(self):
        print("\n=== Restore Database ===")

        backup_name = input("Enter backup file name to restore: ")

        # --------------------------------------------------
        # CODE SMELL / VULNERABILITY #2:
        # Command Injection
        # --------------------------------------------------
        command = "cp backups/" + backup_name + " employees.db"

        print("Executing:", command)

        try:
            os.system(command)
            print("Restore completed.")
        except Exception as e:
            print("Restore failed:", e)

    def display_employees(self):
        print("\n=== Employee List ===")

        try:
            self.cursor.execute("SELECT * FROM employees")

            records = self.cursor.fetchall()

            if not records:
                print("No employees found.")
                return

            for record in records:
                print(
                    f"ID: {record[0]}, "
                    f"Name: {record[1]}, "
                    f"Department: {record[2]}, "
                    f"Salary: {record[3]}"
                )

        except Exception as e:
            print("Error:", e)

    def menu(self):

        while True:
            print("\n")
            print("1. Add Employee")
            print("2. Search Employee")
            print("3. Display Employees")
            print("4. Backup Database")
            print("5. Restore Database")
            print("6. Exit")

            choice = input("Select option: ")

            if choice == "1":
                self.add_employee()

            elif choice == "2":
                self.search_employee()

            elif choice == "3":
                self.display_employees()

            elif choice == "4":
                self.backup_database()

            elif choice == "5":
                self.restore_database()

            elif choice == "6":
                print("Exiting...")
                break

            else:
                print("Invalid option.")

        self.conn.close()


if __name__ == "__main__":
    system = EmployeeManagementSystem()
    system.menu()