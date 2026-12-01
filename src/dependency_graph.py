
import networkx as nx


def build_dependency_graph(dependencies):
    """
    Build a directed dependency graph.

    Each node represents a function.

    Edge A -> B means:
        Function A calls function B.

    Args:
        dependencies:
            {
                "main.py::main": [
                    "report.py::generate_report"
                ]
            }

    Returns:
        A NetworkX DiGraph.
    """

    graph = nx.DiGraph()

    for caller, called_functions in dependencies.items():

        graph.add_node(caller)

        for callee in called_functions:

            graph.add_edge(caller, callee)

    return graph
