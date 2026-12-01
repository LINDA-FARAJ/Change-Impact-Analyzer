
from src.dependency_analyzer import extract_project_dependencies


def test_from_import_cross_file_dependency():

    files = {
        "main.py": """
from services.payroll import calculate_salary

def main():
    calculate_salary()
""",
        "services/__init__.py": "",
        "services/payroll.py": """
def calculate_salary():
    return 100
"""
    }

    result = extract_project_dependencies(files)

    assert (
        "services/payroll.py::calculate_salary"
        in result["main.py::main"]
    )


def test_import_module_cross_file_dependency():

    files = {
        "main.py": """
import services.payroll

def main():
    services.payroll.calculate_salary()
""",
        "services/__init__.py": "",
        "services/payroll.py": """
def calculate_salary():
    return 100
"""
    }

    result = extract_project_dependencies(files)

    assert (
        "services/payroll.py::calculate_salary"
        in result["main.py::main"]
    )


def test_same_file_dependency_still_works():

    files = {
        "service.py": """
def calculate():
    pass

def main():
    calculate()
"""
    }

    result = extract_project_dependencies(files)

    assert (
        "service.py::calculate"
        in result["service.py::main"]
    )
