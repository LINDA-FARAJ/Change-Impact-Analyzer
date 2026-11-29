def format_employee(employee):
    return f"{employee['id']} - {employee['name']}"


def generate_employee_report(employee):
    formatted = format_employee(employee)
    return "Updated Employee Report: " + formatted


def export_pdf(report):
    return "PDF: " + report


def generate_salary_summary(salary):
    return f"Salary summary: {salary}"
