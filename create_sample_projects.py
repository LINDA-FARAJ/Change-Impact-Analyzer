
from pathlib import Path

BASE_DIR = Path(__file__).parent / "sample_projects_multi"

OLD_PROJECT = BASE_DIR / "old_project"
NEW_PROJECT = BASE_DIR / "new_project"


def create_project(project_path, files):
    for relative_path, content in files.items():
        file_path = project_path / relative_path
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.write_text(content.strip() + "\n", encoding="utf-8")


old_files = {

    "main.py": '''
from services.employee_service import get_employee
from services.project_service import assign_employee
from reports.employee_report import generate_employee_report


def main():
    employee = get_employee(1)
    assign_employee(1, 10)
    generate_employee_report(employee)


if __name__ == "__main__":
    main()
''',

    "models/__init__.py": '''
''',

    "models/employee.py": '''
class Employee:

    def __init__(self, employee_id, name, salary):
        self.employee_id = employee_id
        self.name = name
        self.salary = salary

    def get_details(self):
        return {
            "id": self.employee_id,
            "name": self.name,
            "salary": self.salary
        }

    def calculate_annual_salary(self):
        return self.salary * 12
''',

    "models/project.py": '''
class Project:

    def __init__(self, project_id, name):
        self.project_id = project_id
        self.name = name

    def get_details(self):
        return {
            "id": self.project_id,
            "name": self.name
        }

    def is_active(self):
        return True
''',

    "services/__init__.py": '''
''',

    "services/employee_service.py": '''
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
        "salary": 3000
    }


def get_employee(employee_id):
    employee = find_employee(employee_id)

    if employee:
        return employee

    return None


def update_employee(employee_id, new_salary):
    employee = find_employee(employee_id)

    if employee:
        employee["salary"] = new_salary

    return employee


def delete_employee(employee_id):
    return find_employee(employee_id) is not None


def deactivate_employee(employee_id):
    return "Employee deactivated"
''',

    "services/project_service.py": '''
def find_project(project_id):
    return {
        "id": project_id,
        "name": "Education Platform"
    }


def create_project(project_id, name):
    return {
        "id": project_id,
        "name": name
    }


def assign_employee(project_id, employee_id):
    project = find_project(project_id)

    if project:
        return {
            "project_id": project_id,
            "employee_id": employee_id
        }

    return None


def get_project(project_id):
    return find_project(project_id)
''',

    "utils/__init__.py": '''
''',

    "utils/validators.py": '''
def validate_employee_id(employee_id):
    return employee_id > 0


def validate_email(email):
    return "@" in email and "." in email


def validate_salary(salary):
    return salary >= 0
''',

    "utils/payroll.py": '''
def calculate_salary(base_salary, bonus):
    return base_salary + bonus


def calculate_bonus(salary):
    return salary * 0.10


def calculate_tax(salary):
    return salary * 0.05
''',

    "reports/__init__.py": '''
''',

    "reports/employee_report.py": '''
def format_employee(employee):
    return f"{employee['id']} - {employee['name']}"


def generate_employee_report(employee):
    formatted = format_employee(employee)
    return "Employee Report: " + formatted


def export_csv(report):
    return "CSV: " + report
'''
}


new_files = {

    "main.py": '''
from services.employee_service import get_employee
from services.project_service import assign_employee
from reports.employee_report import generate_employee_report


def main():
    employee = get_employee(1)
    assign_employee(1, 10)
    generate_employee_report(employee)


if __name__ == "__main__":
    main()
''',

    "models/__init__.py": '''
''',

    "models/employee.py": '''
class Employee:

    def __init__(self, employee_id, name, salary):
        self.employee_id = employee_id
        self.name = name
        self.salary = salary

    def get_details(self):
        return {
            "id": self.employee_id,
            "name": self.name,
            "salary": self.salary
        }

    def calculate_annual_salary(self):
        return self.salary * 12

    def is_high_salary(self):
        return self.salary >= 5000
''',

    "models/project.py": '''
class Project:

    def __init__(self, project_id, name):
        self.project_id = project_id
        self.name = name

    def get_details(self):
        return {
            "id": self.project_id,
            "name": self.name
        }

    def is_active(self):
        return True

    def close_project(self):
        return "Project closed"
''',

    "services/__init__.py": '''
''',

    "services/employee_service.py": '''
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
''',

    "services/project_service.py": '''
def find_project(project_id):
    return {
        "id": project_id,
        "name": "Education Platform"
    }


def create_project(project_id, name):
    return {
        "id": project_id,
        "name": name
    }


def assign_employee(project_id, employee_id):
    project = find_project(project_id)

    if project and employee_id > 0:
        return {
            "project_id": project_id,
            "employee_id": employee_id,
            "status": "assigned"
        }

    return None


def get_project(project_id):
    return find_project(project_id)


def archive_project(project_id):
    project = find_project(project_id)

    if project:
        return "Project archived"

    return "Project not found"
''',

    "utils/__init__.py": '''
''',

    "utils/validators.py": '''
def validate_employee_id(employee_id):
    return employee_id > 0


def validate_email(email):
    return "@" in email and "." in email


def validate_salary(salary):
    return salary >= 0


def validate_phone(phone):
    return phone.isdigit() and len(phone) >= 10
''',

    "utils/payroll.py": '''
def calculate_salary(base_salary, bonus):
    return base_salary + bonus


def calculate_tax(salary):
    return salary * 0.05


def calculate_net_salary(base_salary, bonus):
    gross = calculate_salary(base_salary, bonus)
    tax = calculate_tax(gross)
    return gross - tax
''',

    "reports/__init__.py": '''
''',

    "reports/employee_report.py": '''
def format_employee(employee):
    return f"{employee['id']} - {employee['name']}"


def generate_employee_report(employee):
    formatted = format_employee(employee)
    return "Updated Employee Report: " + formatted


def export_pdf(report):
    return "PDF: " + report


def generate_salary_summary(salary):
    return f"Salary summary: {salary}"
'''
}


def main():
    create_project(OLD_PROJECT, old_files)
    create_project(NEW_PROJECT, new_files)

    print("=" * 55)
    print("Sample projects created successfully!")
    print("=" * 55)

    print(f"Old project: {OLD_PROJECT}")
    print(f"New project: {NEW_PROJECT}")

    print("\nOld project files:")
    for path in sorted(OLD_PROJECT.rglob("*.py")):
        print("  ", path.relative_to(OLD_PROJECT))

    print("\nNew project files:")
    for path in sorted(NEW_PROJECT.rglob("*.py")):
        print("  ", path.relative_to(NEW_PROJECT))


if __name__ == "__main__":
    main()
