
import networkx as nx
from metric_dimension import (
    find_metric_dimension,
    get_distance_vector,
    is_resolving_set
)


def run_tests():

    # Test 1: Cycle graph with 5 vertices
    cycle = nx.cycle_graph(5)
    landmarks, dimension = find_metric_dimension(cycle)

    print("Cycle Graph C5")
    print("Landmarks:", landmarks)
    print("Metric Dimension:", dimension)
    print("Expected: 2\n")

    assert dimension == 2

    # Test 2: Path graph with 5 vertices
    path = nx.path_graph(5)
    landmarks, dimension = find_metric_dimension(path)

    print("Path Graph P5")
    print("Landmarks:", landmarks)
    print("Metric Dimension:", dimension)
    print("Expected: 1\n")

    assert dimension == 1

    # Test 3: Complete graph with 5 vertices
    complete = nx.complete_graph(5)
    landmarks, dimension = find_metric_dimension(complete)

    print("Complete Graph K5")
    print("Landmarks:", landmarks)
    print("Metric Dimension:", dimension)
    print("Expected: 4\n")

    assert dimension == 4

    print("All tests passed successfully!")


if __name__ == "__main__":
    run_tests()
