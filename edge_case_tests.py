# ==================================================
# MINI-COURIER PLANNER
# EDGE CASE TESTING
# ==================================================

from algorithms.sorting import merge_sort
from algorithms.knapsack import knapsack
from algorithms.dijkstra import dijkstra
from algorithms.nearest_neighbour import nearest_neighbour


def run_edge_tests():

    print("\n===== EDGE CASE TESTING =====")

    # TEST 1: EMPTY MERGE SORT

    result = merge_sort([])

    assert result == []

    print("PASS: Empty Sorting Input")

    # TEST 2: SINGLE ELEMENT SORT

    parcel = [
        {"id": "P1", "deadline": "10:00", "priority": 8}
    ]

    result = merge_sort(parcel)

    assert len(result) == 1
    assert result[0]["id"] == "P1"

    print("PASS: Single Parcel Sorting")

    # TEST 3: ZERO KNAPSACK CAPACITY

    items = [
        {"id": "P1", "weight": 4, "priority": 9},
        {"id": "P2", "weight": 3, "priority": 7}
    ]

    selected, priority = knapsack(items, 0)

    assert selected == []
    assert priority == 0

    print("PASS: Zero Vehicle Capacity")

    # TEST 4: NO PARCEL FITS

    selected, priority = knapsack(items, 2)

    assert selected == []
    assert priority == 0

    print("PASS: No Parcel Fits Capacity")

    # TEST 5: DIJKSTRA WITH DISCONNECTED LOCATION

    graph = {
        "Warehouse": {"A": 5},
        "A": {"Warehouse": 5},
        "B": {}
    }

    distances = dijkstra(graph, "Warehouse")

    assert distances["Warehouse"] == 0
    assert distances["A"] == 5
    assert distances["B"] == float("inf")

    print("PASS: Disconnected Location Detection")

    # TEST 6: NEAREST NEIGHBOUR UNREACHABLE LOCATION

    matrix = {
        "Warehouse": {
            "Warehouse": 0,
            "A": 5,
            "B": float("inf")
        },
        "A": {
            "Warehouse": 5,
            "A": 0,
            "B": float("inf")
        },
        "B": {
            "Warehouse": float("inf"),
            "A": float("inf"),
            "B": 0
        }
    }

    try:

        nearest_neighbour(matrix, "Warehouse")

        raise AssertionError(
            "Unreachable location was not detected."
        )

    except ValueError:

        print("PASS: Unreachable Route Detection")

    print("\nALL EDGE CASE TESTS COMPLETED!")


if __name__ == "__main__":

    run_edge_tests()