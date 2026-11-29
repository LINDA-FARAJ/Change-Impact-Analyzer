import pytest

from src.function_extractor import extract_functions


def test_extract_single_function():

    source = """
def greet(name):
    print(name)
"""

    result = extract_functions(source)

    assert "greet" in result
    assert result["greet"]["arguments"] == ["name"]


def test_extract_multiple_functions():

    source = """
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b
"""

    result = extract_functions(source)

    assert len(result) == 2
    assert "add" in result
    assert "subtract" in result


def test_extract_function_line_numbers():

    source = """


def calculate(x):
    return x * 2
"""

    result = extract_functions(source)

    assert result["calculate"]["line"] == 4
    assert result["calculate"]["end_line"] == 5


def test_extract_method_inside_class():

    source = """
class User:
    def get_name(self):
        return "User"
"""

    result = extract_functions(source)

    assert "User.get_name" in result

    assert result["User.get_name"]["name"] == "get_name"

    assert result["User.get_name"]["qualified_name"] == "User.get_name"

    assert result["User.get_name"]["arguments"] == ["self"]


def test_extract_async_function():

    source = """
async def fetch_data(url):
    return url
"""

    result = extract_functions(source)

    assert "fetch_data" in result
    assert result["fetch_data"]["is_async"] is True


def test_empty_source_returns_empty_dictionary():

    result = extract_functions("")

    assert result == {}

def test_extract_methods_with_same_name_in_different_classes():

    source = """
class User:
    def save(self):
        pass

class Product:
    def save(self):
        pass
"""

    result = extract_functions(source)

    assert "User.save" in result
    assert "Product.save" in result
    assert len(result) == 2


def test_extract_method_from_nested_class():

    source = """
class Company:
    class Employee:
        def get_name(self):
            return "Employee"
"""

    result = extract_functions(source)

    assert "Company.Employee.get_name" in result


def test_extract_nested_function():

    source = """
def outer():
    def inner():
        pass
"""

    result = extract_functions(source)

    assert "outer" in result
    assert "outer.inner" in result


def test_invalid_python_code_raises_error():

    source = """
def broken(
    print("Hello")
"""

    with pytest.raises(ValueError):
        extract_functions(source)