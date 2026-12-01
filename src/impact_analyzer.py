
from collections import deque


def analyze_impact(graph, changed_functions):
    """
    Analyze direct and indirect impact using BFS.

    Graph direction:
        Caller -> Callee

    Direct impact:
        Functions that directly call a changed function.

    Indirect impact:
        Functions that depend on directly impacted functions.
    """

    changed_functions = {
        function
        for function in changed_functions
        if function in graph
    }

    direct = set()
    indirect = set()

    # Analyze each changed function independently.
    for changed_function in changed_functions:

        queue = deque([(changed_function, 0)])
        visited = {changed_function}

        while queue:

            current_function, depth = queue.popleft()

            for caller in graph.predecessors(current_function):

                if caller in visited:
                    continue

                visited.add(caller)

                if depth == 0:
                    direct.add(caller)
                else:
                    indirect.add(caller)

                queue.append((caller, depth + 1))

    # A function should not appear in both categories.
    indirect -= direct

    return {
        "direct": sorted(direct),
        "indirect": sorted(indirect)
    }
