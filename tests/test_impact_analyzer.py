
from src.dependency_graph import build_dependency_graph
from src.impact_analyzer import analyze_impact


def test_detect_direct_impact():
    dependencies = {
        "main": ["get_user"],
        "get_user": []
    }

    graph = build_dependency_graph(dependencies)

    result = analyze_impact(graph, ["get_user"])

    assert result["direct"] == ["main"]
    assert result["indirect"] == []


def test_detect_indirect_impact():
    dependencies = {
        "generate_report": ["calculate_salary"],
        "calculate_salary": ["get_user"],
        "get_user": []
    }

    graph = build_dependency_graph(dependencies)

    result = analyze_impact(graph, ["get_user"])

    assert result["direct"] == ["calculate_salary"]
    assert result["indirect"] == ["generate_report"]


def test_detect_multiple_direct_impacts():
    dependencies = {
        "main": ["get_user", "calculate"],
        "get_user": [],
        "calculate": []
    }

    graph = build_dependency_graph(dependencies)

    result = analyze_impact(graph, ["get_user", "calculate"])

    assert result["direct"] == ["main"]
    assert result["indirect"] == []


def test_detect_impact_in_multiple_levels():
    dependencies = {
        "report": ["service"],
        "service": ["controller"],
        "controller": ["repository"],
        "repository": []
    }

    graph = build_dependency_graph(dependencies)

    result = analyze_impact(graph, ["repository"])

    assert result["direct"] == ["controller"]
    assert result["indirect"] == ["report", "service"]


def test_no_impact():
    dependencies = {
        "get_user": [],
        "calculate": []
    }

    graph = build_dependency_graph(dependencies)

    result = analyze_impact(graph, ["get_user"])

    assert result == {
        "direct": [],
        "indirect": []
    }


def test_unknown_changed_function():
    graph = build_dependency_graph({})

    result = analyze_impact(graph, ["unknown_function"])

    assert result == {
        "direct": [],
        "indirect": []
    }


def test_handle_circular_dependencies():
    dependencies = {
        "function_a": ["function_b"],
        "function_b": ["function_a"]
    }

    graph = build_dependency_graph(dependencies)

    result = analyze_impact(graph, ["function_a"])

    assert result["direct"] == ["function_b"]
    assert result["indirect"] == []
