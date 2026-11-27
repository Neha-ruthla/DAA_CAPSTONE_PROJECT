# ==========================================
# TESTING AND VALIDATION
# MINI-COURIER PLANNER
# ==========================================

from algorithms.sorting import merge_sort
from algorithms.knapsack import knapsack
from algorithms.dijkstra import dijkstra
from algorithms.nearest_neighbour import (
    create_distance_matrix,
    nearest_neighbour
)


def run_tests():

    print("\n===== ALGORITHM TESTING =====")

    # TEST 1: MERGE SORT
    parcels = [
        {"id": "P1", "deadline": "12:00", "priority": 9},
        {"id": "P2", "deadline": "11:00", "priority": 7},
        {"id": "P3", "deadline": "14:00", "priority": 10}
    ]

    sorted_parcels = merge_sort(parcels)

    assert [p["id"] for p in sorted_parcels] == [
        "P2", "P1", "P3"
    ]

    print("PASS: Merge Sort")


    # TEST 2: EMPTY SORTING INPUT
    assert merge_sort([]) == []

    print("PASS: Empty Sorting Input")


    # TEST 3: KNAPSACK
    items = [
        {"id": "P1", "weight": 4, "priority": 9},
        {"id": "P2", "weight": 2, "priority": 7},
        {"id": "P3", "weight": 5, "priority": 10},
        {"id": "P4", "weight": 3, "priority": 8},
        {"id": "P5", "weight": 6, "priority": 6}
    ]

    selected, total_priority = knapsack(items, 10)

    assert total_priority == 25
    assert sum(p["weight"] for p in selected) == 10

    print("PASS: Knapsack Optimization")


    # TEST 4: ZERO CAPACITY
    selected, priority = knapsack(items, 0)

    assert selected == []
    assert priority == 0

    print("PASS: Zero Capacity")


    # TEST 5: DIJKSTRA
    graph = {
        "Warehouse": {"A": 4, "B": 2},
        "A": {"Warehouse": 4, "B": 1},
        "B": {"Warehouse": 2, "A": 1}
    }

    distances = dijkstra(graph, "Warehouse")

    assert distances["A"] == 3
    assert distances["B"] == 2

    print("PASS: Dijkstra Shortest Path")


    # TEST 6: NEAREST NEIGHBOUR
    matrix = create_distance_matrix(graph)

    route, distance = nearest_neighbour(
        matrix, "Warehouse"
    )

    assert route[0] == "Warehouse"
    assert route[-1] == "Warehouse"
    assert set(route) == set(graph.keys())

    print("PASS: Nearest Neighbour Route")


    print("\nALL TESTS PASSED SUCCESSFULLY!")


if __name__ == "__main__":
    run_tests()