
from src.dependency_graph import build_dependency_graph


def test_build_empty_graph():
    graph = build_dependency_graph({})

    assert graph.number_of_nodes() == 0
    assert graph.number_of_edges() == 0


def test_add_function_without_dependencies():
    dependencies = {
        "get_user": []
    }

    graph = build_dependency_graph(dependencies)

    assert "get_user" in graph.nodes
    assert graph.number_of_edges() == 0


def test_build_single_dependency():
    dependencies = {
        "main": ["get_user"],
        "get_user": []
    }

    graph = build_dependency_graph(dependencies)

    assert graph.has_edge("get_user", "main")


def test_build_multiple_dependencies():
    dependencies = {
        "main": ["get_user", "calculate"],
        "get_user": [],
        "calculate": []
    }

    graph = build_dependency_graph(dependencies)

    assert graph.has_edge("get_user", "main")
    assert graph.has_edge("calculate", "main")
    assert graph.number_of_edges() == 2


def test_add_dependency_node_not_in_keys():
    dependencies = {
        "main": ["external_function"]
    }

    graph = build_dependency_graph(dependencies)

    assert "main" in graph.nodes
    assert "external_function" in graph.nodes
    assert graph.has_edge("external_function", "main")
