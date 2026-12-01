
import ast
from pathlib import PurePosixPath


def extract_dependencies(source_code):
    """
    Extract function call dependencies from a single Python source file.

    Keeps backward compatibility with the original API.
    """

    try:
        tree = ast.parse(source_code)
    except SyntaxError:
        raise ValueError("Invalid Python source code")

    functions = {}

    def visit_node(node, parent_name=""):
        for child in ast.iter_child_nodes(node):

            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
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

    function_names = set(functions)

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
                        name for name in function_names
                        if name.split(".")[-1] == called_name
                    ]

                    if len(matching_functions) == 1:
                        calls.add(matching_functions[0])

        function_calls[function_name] = sorted(calls)

    return function_calls


def extract_project_dependencies(project_files):
    """
    Extract dependencies across all Python files in a project.

    Args:
        project_files:
            Dictionary mapping relative file paths to source code.

    Returns:
        Dictionary:
            {
                "file.py::function": [
                    "other_file.py::called_function"
                ]
            }
    """

    modules = {}
    all_functions = {}
    imports = {}

    # Convert file paths into Python module names.
    for file_path, source_code in project_files.items():

        normalized_path = file_path.replace("\\", "/")
        path = PurePosixPath(normalized_path)

        if path.name == "__init__.py":
            module_name = ".".join(path.parent.parts)
        else:
            module_name = ".".join(
                path.with_suffix("").parts
            )

        if module_name == ".":
            module_name = ""

        modules[module_name] = file_path

        try:
            tree = ast.parse(source_code)
        except SyntaxError:
            continue

        modules[file_path] = tree

        file_dependencies = extract_dependencies(source_code)

        for function_name in file_dependencies:
            qualified_name = f"{file_path}::{function_name}"

            all_functions[qualified_name] = {
                "file_path": file_path,
                "function_name": function_name,
                "short_name": function_name.split(".")[-1]
            }

        imports[file_path] = tree

    # Build a lookup table for imported names.
    import_maps = {}

    for file_path, tree in imports.items():

        import_map = {}

        for node in ast.walk(tree):

            if isinstance(node, ast.ImportFrom):
                for alias in node.names:
                    if alias.name == "*":
                        continue

                    local_name = alias.asname or alias.name

                    import_map[local_name] = {
                        "module": node.module,
                        "name": alias.name,
                        "level": node.level
                    }

            elif isinstance(node, ast.Import):
                for alias in node.names:
                    local_name = alias.asname or alias.name.split(".")[0]

                    import_map[local_name] = {
                        "module": alias.name,
                        "name": None,
                        "level": 0
                    }

        import_maps[file_path] = import_map

    # Resolve relative and absolute module names.
    def resolve_module(file_path, module_name, level=0):

        normalized_path = PurePosixPath(
            file_path.replace("\\", "/")
        )

        package_parts = list(normalized_path.parent.parts)

        if normalized_path.name == "__init__.py":
            package_parts = list(normalized_path.parent.parts)

        if level:
            remove_count = level - 1

            if remove_count > len(package_parts):
                return None

            if remove_count:
                package_parts = package_parts[:-remove_count]

            if module_name:
                package_parts.extend(module_name.split("."))

            return ".".join(package_parts)

        return module_name or ""

    # Extract the complete dotted path from an AST node.
    def get_attribute_path(node):
        """
        Example:
            services.payroll.calculate_salary

        Returns:
            services.payroll.calculate_salary
        """

        parts = []

        while isinstance(node, ast.Attribute):
            parts.append(node.attr)
            node = node.value

        if isinstance(node, ast.Name):
            parts.append(node.id)
            return ".".join(reversed(parts))

        return None

    # Resolve a module and function name to a project function.
    def find_function(module_name, function_name):

        if not function_name:
            return None

        target_file = modules.get(module_name)

        if not target_file:
            return None

        qualified_name = f"{target_file}::{function_name}"

        if qualified_name in all_functions:
            return qualified_name

        matches = [
            key for key, value in all_functions.items()
            if value["file_path"] == target_file
            and value["short_name"] == function_name
        ]

        return matches[0] if len(matches) == 1 else None

    project_dependencies = {}

    for file_path, tree in imports.items():

        file_functions = extract_dependencies(
            project_files[file_path]
        )

        import_map = import_maps.get(file_path, {})

        # Build dependencies for each function.
        function_nodes = {}

        def collect_functions(node, parent_name=""):

            for child in ast.iter_child_nodes(node):

                if isinstance(
                    child,
                    (ast.FunctionDef, ast.AsyncFunctionDef)
                ):
                    name = (
                        f"{parent_name}.{child.name}"
                        if parent_name else child.name
                    )

                    function_nodes[name] = child
                    collect_functions(child, name)

                elif isinstance(child, ast.ClassDef):
                    name = (
                        f"{parent_name}.{child.name}"
                        if parent_name else child.name
                    )
                    collect_functions(child, name)

                else:
                    collect_functions(child, parent_name)

        collect_functions(tree)

        for function_name, function_node in function_nodes.items():

            caller = f"{file_path}::{function_name}"
            called_functions = set(file_functions.get(function_name, []))

            for node in ast.walk(function_node):

                if not isinstance(node, ast.Call):
                    continue

                call = node.func

                # Handle:
                # from services.payroll import calculate_salary
                # calculate_salary()
                if isinstance(call, ast.Name):
                    called_name = call.id

                    imported = import_map.get(called_name)

                    if imported and imported["name"]:
                        module = resolve_module(
                            file_path,
                            imported["module"],
                            imported["level"]
                        )

                        target = find_function(
                            module,
                            imported["name"]
                        )

                        if target:
                            called_functions.discard(called_name)
                            called_functions.add(target)

                # Handle:
                # import services.payroll
                # services.payroll.calculate_salary()
                elif isinstance(call, ast.Attribute):

                    # Handle:
                    # import services.payroll
                    # services.payroll.calculate_salary()
                    #
                    # Also handle:
                    # import services.payroll as payroll
                    # payroll.calculate_salary()

                    full_path = get_attribute_path(call)

                    if full_path:
                        path_parts = full_path.split(".")

                        # Try resolving the longest imported prefix.
                        for index in range(len(path_parts) - 1, 0, -1):

                            module_alias = ".".join(
                                path_parts[:index]
                            )

                            imported = import_map.get(module_alias)

                            if not imported or imported["name"] is not None:
                                continue

                            module_name = imported["module"]

                            if not module_name:
                                continue

                            module_parts = module_name.split(".")

                            # Normal import:
                            # import services.payroll
                            # services.payroll.calculate_salary()
                            if module_alias == module_parts[0]:

                                if path_parts[:len(module_parts)] != module_parts:
                                    continue

                                function_parts = path_parts[len(module_parts):]

                            # Aliased import:
                            # import services.payroll as payroll
                            # payroll.calculate_salary()
                            else:
                                function_parts = path_parts[index:]

                            if not function_parts:
                                continue

                            module = resolve_module(
                                file_path,
                                module_name,
                                imported["level"]
                            )

                            function_name = ".".join(function_parts)

                            target = find_function(
                                module,
                                function_name
                            )

                            if target:
                                called_functions.add(target)
                                break
            project_dependencies[caller] = []

            for called_name in called_functions:

                if "::" in called_name:
                    target = called_name

                else:
                    target = f"{file_path}::{called_name}"

                if target in all_functions:
                    project_dependencies[caller].append(target)

            project_dependencies[caller].sort()

    return project_dependencies
