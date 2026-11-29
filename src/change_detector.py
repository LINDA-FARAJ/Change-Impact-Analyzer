
import ast

from src.function_extractor import extract_functions


def get_function_structure(node):
    """
    Convert a function AST node into a comparable structure.
    Line numbers and formatting are excluded from comparison.
    """

    return ast.dump(node, include_attributes=False)


def detect_changes(old_source, new_source):
    """
    Compare functions between old and new Python source code.

    Returns:
        A dictionary containing:
        added, removed, modified, unchanged
    """

    old_functions = extract_functions(old_source)
    new_functions = extract_functions(new_source)

    old_tree = ast.parse(old_source)
    new_tree = ast.parse(new_source)

    def collect_function_nodes(tree):
        nodes = {}

        def visit(node, parent_name=""):

            for child in ast.iter_child_nodes(node):

                if isinstance(
                    child,
                    (ast.FunctionDef, ast.AsyncFunctionDef)
                ):

                    qualified_name = (
                        f"{parent_name}.{child.name}"
                        if parent_name
                        else child.name
                    )

                    nodes[qualified_name] = child

                    visit(child, qualified_name)

                elif isinstance(child, ast.ClassDef):

                    class_name = (
                        f"{parent_name}.{child.name}"
                        if parent_name
                        else child.name
                    )

                    visit(child, class_name)

                else:
                    visit(child, parent_name)

        visit(tree)

        return nodes

    old_nodes = collect_function_nodes(old_tree)
    new_nodes = collect_function_nodes(new_tree)

    old_names = set(old_functions.keys())
    new_names = set(new_functions.keys())

    added = sorted(new_names - old_names)
    removed = sorted(old_names - new_names)

    common_names = old_names & new_names

    modified = []
    unchanged = []

    for name in sorted(common_names):

        old_structure = get_function_structure(old_nodes[name])
        new_structure = get_function_structure(new_nodes[name])

        if old_structure != new_structure:
            modified.append(name)
        else:
            unchanged.append(name)

    return {
        "added": added,
        "removed": removed,
        "modified": modified,
        "unchanged": unchanged
    }
