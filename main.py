import json
from pathlib import Path


EMPLOYEE_FILE = Path(__file__).with_name("employee.json")


def load_employees():
    try:
        with open(EMPLOYEE_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_employees(employees):
    with open(EMPLOYEE_FILE, "w", encoding="utf-8") as file:
        json.dump(employees, file, indent=4)


def add_employee():
    employees = load_employees()
    employee_id = input("Enter employee ID: ").strip()

    if any(str(employee["id"]) == employee_id for employee in employees):
        print("ID already exists.")
        return

    name = input("Enter name: ").strip()
    department = input("Enter department: ").strip()
    salary = int(input("Enter salary: "))

    employees.append(
        {
            "id": employee_id,
            "name": name,
            "department": department,
            "salary": salary,
        }
    )
    save_employees(employees)
    print("Employee added successfully.")


def display_employees():
    employees = load_employees()
    if not employees:
        print("No employee data found.")
        return

    for employee in employees:
        print(
            f"ID: {employee['id']}, Name: {employee['name']}, "
            f"Department: {employee['department']}, Salary: {employee['salary']}"
        )


if __name__ == "__main__":
    add_employee()
    display_employees()


