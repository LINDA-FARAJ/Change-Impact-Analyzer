
from asyncio import graph

from src.project_analyzer import analyze_projects


def test_compare_old_and_new_projects(tmp_path):

    old_project = tmp_path / "old"
    new_project = tmp_path / "new"

    old_project.mkdir()
    new_project.mkdir()

    (old_project / "service.py").write_text(
        """
def unchanged():
    pass

def changed():
    return 1

def removed():
    pass
""",
        encoding="utf-8"
    )

    (new_project / "service.py").write_text(
        """
def unchanged():
    pass

def changed():
    return 2

def added():
    pass
""",
        encoding="utf-8"
    )

    result = analyze_projects(
        str(old_project),
        str(new_project)
    )

    changes = result["changes"]

    assert "service.py::added" in changes["added"]
    assert "service.py::removed" in changes["removed"]
    assert "service.py::changed" in changes["modified"]
    assert "service.py::unchanged" in changes["unchanged"]


def test_build_project_dependency_graph(tmp_path):

    old_project = tmp_path / "old"
    new_project = tmp_path / "new"

    old_project.mkdir()
    new_project.mkdir()

    source = """
def get_user():
    return "Linda"

def main():
    get_user()
"""

    (old_project / "service.py").write_text(
        source,
        encoding="utf-8"
    )

    (new_project / "service.py").write_text(
        source,
        encoding="utf-8"
    )

    result = analyze_projects(
        str(old_project),
        str(new_project)
    )

    graph = result["graph"]

    assert graph.has_edge(
        "service.py::get_user",
        "service.py::main"
    )

def test_build_cross_file_project_dependency_graph(tmp_path):
    old_project = tmp_path / "old"
    new_project = tmp_path / "new"

    (old_project / "services").mkdir(parents=True)
    (new_project / "services").mkdir(parents=True)

    old_main = """
from services.payroll import calculate_salary

def main():
    calculate_salary()
"""

    new_main = """
from services.payroll import calculate_salary

def main():
    calculate_salary()
"""

    payroll_source = """
def calculate_salary():
    return 100
"""

    (old_project / "main.py").write_text(
        old_main, encoding="utf-8"
    )

    (new_project / "main.py").write_text(
        new_main, encoding="utf-8"
    )

    (old_project / "services" / "__init__.py").write_text(
        "", encoding="utf-8"
    )

    (new_project / "services" / "__init__.py").write_text(
        "", encoding="utf-8"
    )

    (old_project / "services" / "payroll.py").write_text(
        payroll_source, encoding="utf-8"
    )

    (new_project / "services" / "payroll.py").write_text(
        payroll_source, encoding="utf-8"
    )

    result = analyze_projects(
        str(old_project),
        str(new_project)
    )

    graph = result["graph"]
    print("\nGRAPH NODES:")
    print(list(graph.nodes))

    print("\nGRAPH EDGES:")
    print(list(graph.edges)) 
    
    assert graph.has_edge(
        "services/payroll.py::calculate_salary",
        "main.py::main"
    )
