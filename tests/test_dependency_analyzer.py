
from src.dependency_analyzer import extract_dependencies


def test_extract_single_function_call():
    source = """
def get_user():
    return "Linda"

def main():
    get_user()
"""
    result = extract_dependencies(source)
    assert "get_user" in result["main"]


def test_extract_multiple_function_calls():
    source = """
def get_user():
    pass

def calculate():
    pass

def main():
    get_user()
    calculate()
"""
    result = extract_dependencies(source)
    assert set(result["main"]) == {"get_user", "calculate"}


def test_function_without_calls():
    source = """
def get_user():
    return "Linda"
"""
    result = extract_dependencies(source)
    assert result["get_user"] == []


def test_extract_method_calls():
    source = """
class User:
    def get_name(self):
        return "Linda"

    def display(self):
        self.get_name()
"""
    result = extract_dependencies(source)
    assert "User.get_name" in result["User.display"]


def test_ignore_builtin_calls():
    source = """
def main():
    print("Hello")
    len([1, 2, 3])
"""
    result = extract_dependencies(source)
    assert result["main"] == []


def test_empty_source():
    result = extract_dependencies("")
    assert result == {}


def test_extract_nested_function_call():
    source = """
def outer():
    def inner():
        pass

    inner()
"""
    result = extract_dependencies(source)
    assert "outer.inner" in result["outer"]


def test_invalid_python_code():
    import pytest

    with pytest.raises(ValueError):
        extract_dependencies("def broken(")
