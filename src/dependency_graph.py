
import networkx as nx


def build_dependency_graph(dependencies):
    """
    Build a directed dependency graph.

    Each node represents a function.
    An edge A -> B means that function B calls function A.

    Args:
        dependencies: Dictionary where each key is a function
        and its value is a list of functions it calls.

    Returns:
        A NetworkX DiGraph.
    """

    graph = nx.DiGraph()

    for function_name, called_functions in dependencies.items():

        graph.add_node(function_name)

        for called_function in called_functions:

            graph.add_edge(called_function, function_name)

    return graph
