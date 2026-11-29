
from collections import deque


def analyze_impact(graph, changed_functions):
    """
    Analyze direct and indirect impact using Breadth-First Search (BFS).

    Args:
        graph: A directed NetworkX dependency graph.
        changed_functions: A list of modified function names.

    Returns:
        A dictionary containing direct and indirect impacts.
    """

    changed_functions = set(changed_functions)

    direct = set()

    # Find all directly affected functions.
    for function_name in changed_functions:

        if function_name not in graph:
            continue

        direct.update(graph.successors(function_name))

    # Changed functions should not appear in impact results.
    direct.difference_update(changed_functions)

    # Initialize BFS.
    visited = changed_functions.union(direct)
    queue = deque(direct)

    indirect = set()

    # Explore all dependency levels.
    while queue:

        current_function = queue.popleft()

        for dependent in graph.successors(current_function):

            if dependent not in visited:

                visited.add(dependent)
                indirect.add(dependent)

                queue.append(dependent)

    # Return sorted results.
    return {
        "direct": sorted(direct),
        "indirect": sorted(indirect)
    }
