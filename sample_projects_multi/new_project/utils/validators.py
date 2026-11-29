def validate_employee_id(employee_id):
    return employee_id > 0


def validate_email(email):
    return "@" in email and "." in email


def validate_salary(salary):
    return salary >= 0


def validate_phone(phone):
    return phone.isdigit() and len(phone) >= 10
