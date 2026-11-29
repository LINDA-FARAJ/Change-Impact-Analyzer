
import ast


def extract_dependencies(source_code):
    """
    Extract function call dependencies from Python source code.

    Returns:
        A dictionary where:
        - Key: qualified function name
        - Value: list of called functions
    """

    try:
        tree = ast.parse(source_code)

    except SyntaxError:
        raise ValueError("Invalid Python source code")

    functions = {}

    def visit_node(node, parent_name=""):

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

                functions[qualified_name] = child

                visit_node(child, qualified_name)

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

    function_names = set(functions.keys())

    def get_call_name(node):

        if isinstance(node, ast.Name):
            return node.id

        if isinstance(node, ast.Attribute):
            return node.attr

        return None

    function_calls = {}

    for function_name, function_node in functions.items():

        calls = set()

        for node in ast.walk(function_node):

            if isinstance(node, ast.Call):

                called_name = get_call_name(node.func)

                if called_name in function_names:
                    calls.add(called_name)

                elif called_name:

                    matching_functions = [
                        name
                        for name in function_names
                        if name.split(".")[-1] == called_name
                    ]

                    if len(matching_functions) == 1:
                        calls.add(matching_functions[0])

        function_calls[function_name] = sorted(calls)

    return function_calls
