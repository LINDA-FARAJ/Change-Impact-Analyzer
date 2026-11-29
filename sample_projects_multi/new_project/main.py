from services.employee_service import get_employee
from services.project_service import assign_employee
from reports.employee_report import generate_employee_report


def main():
    employee = get_employee(1)
    assign_employee(1, 10)
    generate_employee_report(employee)


if __name__ == "__main__":
    main()
