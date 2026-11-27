# ==================================================
# MINI-COURIER PLANNER
# FINAL INTERACTIVE APPLICATION
# ==================================================

from data_loader import load_parcels, load_graph

from algorithms.sorting import merge_sort
from algorithms.knapsack import knapsack
from algorithms.dijkstra import dijkstra

from algorithms.nearest_neighbour import (
    create_distance_matrix,
    nearest_neighbour
)


def get_capacity():

    while True:

        try:
            capacity = int(
                input("\nEnter vehicle capacity (kg): ")
            )

            if capacity <= 0:
                print("Capacity must be positive.")
                continue

            return capacity

        except ValueError:
            print("Please enter a valid whole number.")


def main():

    print("\n" + "=" * 60)
    print("             MINI-COURIER PLANNER")
    print("=" * 60)

    try:

        # STEP 1: LOAD CSV DATA

        parcels = load_parcels()
        graph = load_graph()

        print("\nCSV DATA LOADED SUCCESSFULLY")
        print("Total Parcels:", len(parcels))
        print("Total Locations:", len(graph))

        # STEP 2: VEHICLE CAPACITY

        capacity = get_capacity()

        # STEP 3: SORT PARCELS

        print("\n1. PARCEL PRIORITIZATION")

        sorted_parcels = merge_sort(parcels)

        for parcel in sorted_parcels:

            print(
                parcel["id"],
                "| Deadline:", parcel["deadline"],
                "| Priority:", parcel["priority"],
                "| Destination:", parcel["destination"]
            )

        # STEP 4: PREPARE KNAPSACK INPUT

        knapsack_items = []

        for parcel in parcels:

            if not float(parcel["weight"]).is_integer():
                raise ValueError(
                    "Knapsack requires whole-number weights."
                )

            item = parcel.copy()
            item["weight"] = int(item["weight"])

            knapsack_items.append(item)

        # STEP 5: PACKING OPTIMIZATION

        print("\n2. OPTIMIZED PACKING PLAN")

        selected, total_priority = knapsack(
            knapsack_items, capacity
        )

        total_weight = sum(
            parcel["weight"] for parcel in selected
        )

        for parcel in selected:

            print(
                parcel["id"],
                "| Weight:", parcel["weight"], "kg",
                "| Priority:", parcel["priority"],
                "| Destination:", parcel["destination"]
            )

        print("\nVehicle Capacity:", capacity, "kg")
        print("Packed Weight:", total_weight, "kg")
        print("Remaining Capacity:", capacity - total_weight, "kg")
        print("Total Priority:", total_priority)

        # STEP 6: DIJKSTRA

        print("\n3. SHORTEST PATH CALCULATION")

        distances = dijkstra(graph, "Warehouse")

        for location, distance in distances.items():
            print(location, ":", distance, "km")

        # STEP 7: ROUTE OPTIMIZATION

        print("\n4. DELIVERY ROUTE OPTIMIZATION")

        if selected:

            destinations = {
                parcel["destination"] for parcel in selected
            }

            missing = destinations - set(graph.keys())

            if missing:
                raise ValueError(
                    f"Unknown destinations: {missing}"
                )

            distance_matrix = create_distance_matrix(graph)

            required_locations = {"Warehouse"} | destinations

            required_matrix = {

                location: {

                    other: distance_matrix[location][other]

                    for other in required_locations

                }

                for location in required_locations
            }

            route, route_distance = nearest_neighbour(
                required_matrix, "Warehouse"
            )

        else:

            route = ["Warehouse"]
            route_distance = 0

        print(" -> ".join(route))
        print("Total Route Distance:", route_distance, "km")

        # STEP 8: FINAL REPORT

        print("\n" + "=" * 60)
        print("             FINAL COURIER REPORT")
        print("=" * 60)

        print("Total Parcels:", len(parcels))
        print("Selected Parcels:", len(selected))
        print("Vehicle Capacity:", capacity, "kg")
        print("Packed Weight:", total_weight, "kg")
        print("Remaining Capacity:", capacity - total_weight, "kg")
        print("Total Priority:", total_priority)
        print("Delivery Route:", " -> ".join(route))
        print("Total Distance:", route_distance, "km")

        print("\nCOURIER PLANNING COMPLETED SUCCESSFULLY!")

    except (ValueError, FileNotFoundError, KeyError) as error:

        print("\nAPPLICATION ERROR:", error)


if __name__ == "__main__":
    main()