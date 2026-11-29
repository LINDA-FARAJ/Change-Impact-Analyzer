def calculate_salary(base_salary, bonus):
    return base_salary + bonus


def calculate_tax(salary):
    return salary * 0.05


def calculate_net_salary(base_salary, bonus):
    gross = calculate_salary(base_salary, bonus)
    tax = calculate_tax(gross)
    return gross - tax
