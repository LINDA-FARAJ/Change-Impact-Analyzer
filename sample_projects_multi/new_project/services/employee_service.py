from models.employee import Employee
from utils.validators import validate_employee_id


def create_employee(employee_id, name, salary):
    if validate_employee_id(employee_id):
        return Employee(employee_id, name, salary)
    return None


def find_employee(employee_id):
    return {
        "id": employee_id,
        "name": "Ahmad",
        "salary": 3500,
        "active": True
    }


def get_employee(employee_id):
    employee = find_employee(employee_id)

    if employee and employee["active"]:
        return employee

    return None


def update_employee(employee_id, new_salary):
    employee = find_employee(employee_id)

    if employee:
        employee["salary"] = new_salary

    return employee


def delete_employee(employee_id):
    return find_employee(employee_id) is not None


def send_employee_notification(employee_id):
    employee = find_employee(employee_id)

    if employee:
        return "Notification sent"

    return "Employee not found"
