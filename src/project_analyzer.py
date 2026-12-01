
from src.project_reader import read_python_files
from src.change_detector import detect_changes
from src.dependency_analyzer import extract_project_dependencies
from src.dependency_graph import build_dependency_graph


def analyze_projects(old_project_path, new_project_path):
    """
    Compare two Python projects and build the dependency graph
    for the new project.
    """

    old_files = read_python_files(old_project_path)
    new_files = read_python_files(new_project_path)

    changes = {
        "added": [],
        "removed": [],
        "modified": [],
        "unchanged": []
    }

    # Compare all Python files using their relative paths.
    all_file_paths = sorted(set(old_files) | set(new_files))

    for file_path in all_file_paths:

        old_source = old_files.get(file_path, "")
        new_source = new_files.get(file_path, "")

        file_changes = detect_changes(old_source, new_source)

        normalized_path = file_path.replace("\\", "/")

        for change_type in changes:

            for function_name in file_changes[change_type]:

                qualified_name = (
                    f"{normalized_path}::{function_name}"
                )

                changes[change_type].append(qualified_name)

    # Normalize paths before extracting project dependencies.
    normalized_new_files = {
        file_path.replace("\\", "/"): source_code
        for file_path, source_code in new_files.items()
    }

    # Extract dependencies across the entire new project.
    project_dependencies = extract_project_dependencies(
        normalized_new_files
    )

    # Build the project dependency graph.
    graph = build_dependency_graph(project_dependencies)

    return {
        "changes": changes,
        "graph": graph,
        "old_file_count": len(old_files),
        "new_file_count": len(new_files)
    }
