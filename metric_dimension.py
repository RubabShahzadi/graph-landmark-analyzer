
import networkx as nx
from itertools import combinations


def get_distance_vector(graph, node, landmarks):
    return tuple(
        nx.shortest_path_length(graph, node, landmark)
        for landmark in landmarks
    )


def is_resolving_set(graph, landmarks):
    vectors = [
        get_distance_vector(graph, node, landmarks)
        for node in graph.nodes()
    ]

    return len(vectors) == len(set(vectors))


def find_metric_dimension(graph):
    if not nx.is_connected(graph):
        raise ValueError("Graph must be connected.")

    nodes = list(graph.nodes())

    for size in range(len(nodes) + 1):
        for landmarks in combinations(nodes, size):
            if is_resolving_set(graph, landmarks):
                return list(landmarks), size

    return None, None
