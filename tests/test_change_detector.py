
from src.change_detector import detect_changes


def test_detect_added_function():

    old_source = """
def get_user():
    return "User"
"""

    new_source = """
def get_user():
    return "User"

def create_user():
    return "New User"
"""

    result = detect_changes(old_source, new_source)

    assert "create_user" in result["added"]


def test_detect_removed_function():

    old_source = """
def get_user():
    return "User"

def delete_user():
    pass
"""

    new_source = """
def get_user():
    return "User"
"""

    result = detect_changes(old_source, new_source)

    assert "delete_user" in result["removed"]


def test_detect_modified_function():

    old_source = """
def calculate(x):
    return x + 1
"""

    new_source = """
def calculate(x):
    return x * 2
"""

    result = detect_changes(old_source, new_source)

    assert "calculate" in result["modified"]


def test_detect_unchanged_function():

    source = """
def get_user():
    return "User"
"""

    result = detect_changes(source, source)

    assert "get_user" in result["unchanged"]


def test_detect_multiple_change_types():

    old_source = """
def get_user():
    return "User"

def delete_user():
    pass

def calculate(x):
    return x + 1
"""

    new_source = """
def get_user():
    return "User"

def calculate(x):
    return x * 2

def create_user():
    return "New User"
"""

    result = detect_changes(old_source, new_source)

    assert "create_user" in result["added"]
    assert "delete_user" in result["removed"]
    assert "calculate" in result["modified"]
    assert "get_user" in result["unchanged"]


def test_empty_sources():

    result = detect_changes("", "")

    assert result == {
        "added": [],
        "removed": [],
        "modified": [],
        "unchanged": []
    }


def test_detect_changes_in_class_methods():

    old_source = """
class User:
    def save(self):
        return True
"""

    new_source = """
class User:
    def save(self):
        return False
"""

    result = detect_changes(old_source, new_source)

    assert "User.save" in result["modified"]


def test_same_method_names_in_different_classes():

    old_source = """
class User:
    def save(self):
        pass

class Product:
    def save(self):
        pass
"""

    new_source = """
class User:
    def save(self):
        return True

class Product:
    def save(self):
        pass
"""

    result = detect_changes(old_source, new_source)

    assert "User.save" in result["modified"]
    assert "Product.save" in result["unchanged"]
