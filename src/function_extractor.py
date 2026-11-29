
import ast


def extract_functions(source_code):
    """
    Extract function definitions from Python source code.

    Returns:
        A dictionary containing function information,
        using qualified names as dictionary keys.
    """

    try:
        tree = ast.parse(source_code)

    except SyntaxError:
        raise ValueError("Invalid Python source code")

    functions = {}

    def visit_node(node, parent_name=""):

        for child in ast.iter_child_nodes(node):

            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):

                function_name = (
                    f"{parent_name}.{child.name}"
                    if parent_name
                    else child.name
                )

                arguments = [
                    argument.arg
                    for argument in child.args.args
                ]

                functions[function_name] = {
                    "name": child.name,
                    "qualified_name": function_name,
                    "arguments": arguments,
                    "line": child.lineno,
                    "end_line": child.end_lineno,
                    "is_async": isinstance(
                        child,
                        ast.AsyncFunctionDef
                    ),
                }

                visit_node(child, function_name)

            elif isinstance(child, ast.ClassDef):

                class_name = (
                    f"{parent_name}.{child.name}"
                    if parent_name
                    else child.name
                )

                visit_node(child, class_name)

            else:
                visit_node(child, parent_name)

    visit_node(tree)

    return functions
