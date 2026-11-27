# ==================================================
# MINI-COURIER PLANNER
# FINAL END-TO-END VALIDATION
# ==================================================

from data_loader import load_parcels, load_graph

from algorithms.sorting import merge_sort
from algorithms.knapsack import knapsack
from algorithms.dijkstra import dijkstra

from algorithms.nearest_neighbour import (
    create_distance_matrix,
    nearest_neighbour
)


def validate_project():

    print("\n" + "=" * 55)
    print("       MINI-COURIER PLANNER")
    print("          FINAL VALIDATION")
    print("=" * 55)

    # TEST 1: CSV DATA LOADING

    parcels = load_parcels()
    graph = load_graph()

    assert len(parcels) > 0
    assert "Warehouse" in graph

    print("\nPASS 1: CSV Data Loading")

    # TEST 2: MERGE SORT

    sorted_parcels = merge_sort(parcels)

    assert len(sorted_parcels) == len(parcels)

    original_ids = sorted(p["id"] for p in parcels)
    sorted_ids = sorted(p["id"] for p in sorted_parcels)

    assert original_ids == sorted_ids

    print("PASS 2: Merge Sort")

    # TEST 3: KNAPSACK OPTIMIZATION

    capacity = 10

    items = []

    for parcel in parcels:

        if not float(parcel["weight"]).is_integer():
            raise ValueError(
                "Knapsack validation requires integer weights."
            )

        item = parcel.copy()
        item["weight"] = int(item["weight"])

        items.append(item)

    selected, total_priority = knapsack(
        items, capacity
    )

    total_weight = sum(
        item["weight"] for item in selected
    )

    assert total_weight <= capacity
    assert total_priority == sum(
        item["priority"] for item in selected
    )

    print("PASS 3: Knapsack Capacity Validation")

    # TEST 4: DIJKSTRA SHORTEST PATH

    distances = dijkstra(graph, "Warehouse")

    assert distances["Warehouse"] == 0

    for location in graph:

        assert location in distances
        assert distances[location] != float("inf")

    print("PASS 4: Dijkstra Connectivity")

    # TEST 5: NEAREST NEIGHBOUR ROUTE

    if selected:

        destinations = {
            item["destination"] for item in selected
        }

        assert destinations.issubset(set(graph.keys()))

        matrix = create_distance_matrix(graph)

        required = {"Warehouse"} | destinations

        required_matrix = {

            location: {

                other: matrix[location][other]

                for other in required

            }

            for location in required
        }

        route, route_distance = nearest_neighbour(
            required_matrix, "Warehouse"
        )

        assert route[0] == "Warehouse"
        assert route[-1] == "Warehouse"
        assert set(route[:-1]) == required
        assert route_distance >= 0

    else:

        route = ["Warehouse"]
        route_distance = 0

    print("PASS 5: Delivery Route Validation")

    # FINAL SUMMARY

    print("\n" + "=" * 55)
    print("          VALIDATION SUMMARY")
    print("=" * 55)

    print("Total Parcels:", len(parcels))
    print("Total Locations:", len(graph))
    print("Selected Parcels:", len(selected))
    print("Packed Weight:", total_weight, "kg")
    print("Vehicle Capacity:", capacity, "kg")
    print("Total Priority:", total_priority)
    print("Delivery Route:", " -> ".join(route))
    print("Route Distance:", route_distance, "km")

    print("\nALL FIVE VALIDATION CHECKS PASSED!")

    print("=" * 55)


if __name__ == "__main__":

    try:

        validate_project()

    except (AssertionError, ValueError, KeyError,
            FileNotFoundError) as error:

        print("\nVALIDATION FAILED:", error)
        raise