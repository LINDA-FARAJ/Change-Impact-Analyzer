def format_employee(employee):
    return f"{employee['id']} - {employee['name']}"


def generate_employee_report(employee):
    formatted = format_employee(employee)
    return "Employee Report: " + formatted


def export_csv(report):
    return "CSV: " + report
