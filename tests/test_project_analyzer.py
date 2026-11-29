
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
