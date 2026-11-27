# ==================================================
# MINI-COURIER PLANNER
# AUTOMATIC DELIVERY REPORT GENERATOR
# ==================================================

from pathlib import Path
from datetime import datetime

from data_loader import load_parcels, load_graph

from algorithms.knapsack import knapsack
from algorithms.dijkstra import dijkstra

from algorithms.nearest_neighbour import (
    create_distance_matrix,
    nearest_neighbour
)


def generate_report():

    print("\n======================================")
    print("       COURIER REPORT GENERATOR")
    print("======================================")

    # STEP 1: LOAD DATA

    parcels = load_parcels()
    graph = load_graph()

    # STEP 2: GET INTEGER VEHICLE CAPACITY

    while True:

        try:

            capacity = int(
                input("\nEnter vehicle capacity (kg): ")
            )

            if capacity <= 0:
                print("Capacity must be positive.")
                continue

            break

        except ValueError:
            print("Enter a valid whole number.")

    # STEP 3: PREPARE INTEGER WEIGHTS

    knapsack_items = []

    for parcel in parcels:

        if not float(parcel["weight"]).is_integer():
            raise ValueError(
                "Knapsack requires whole-number parcel weights."
            )

        item = parcel.copy()
        item["weight"] = int(item["weight"])

        knapsack_items.append(item)

    # STEP 4: KNAPSACK OPTIMIZATION

    selected, total_priority = knapsack(
        knapsack_items, capacity
    )

    total_weight = sum(
        parcel["weight"] for parcel in selected
    )

    # STEP 5: SHORTEST PATHS

    distances = dijkstra(graph, "Warehouse")

    # STEP 6: DELIVERY ROUTE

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

    # STEP 7: GENERATE REPORT

    report = []

    report.append("=" * 55)
    report.append("          MINI-COURIER PLANNER")
    report.append("             DELIVERY REPORT")
    report.append("=" * 55)

    report.append(
        "Generated On: " +
        datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    )

    report.append("\n1. GENERAL INFORMATION")
    report.append("-" * 40)

    report.append(f"Total Parcels: {len(parcels)}")
    report.append(f"Selected Parcels: {len(selected)}")
    report.append(f"Vehicle Capacity: {capacity} kg")
    report.append(f"Packed Weight: {total_weight} kg")
    report.append(
        f"Remaining Capacity: {capacity - total_weight} kg"
    )
    report.append(f"Total Priority: {total_priority}")

    report.append("\n2. SELECTED PARCEL DETAILS")
    report.append("-" * 40)

    for parcel in selected:

        report.append(
            f"{parcel['id']} | "
            f"Weight: {parcel['weight']} kg | "
            f"Priority: {parcel['priority']} | "
            f"Deadline: {parcel['deadline']} | "
            f"Destination: {parcel['destination']}"
        )

    report.append("\n3. SHORTEST DISTANCES")
    report.append("-" * 40)

    for location, distance in distances.items():

        report.append(f"{location}: {distance} km")

    report.append("\n4. OPTIMIZED DELIVERY ROUTE")
    report.append("-" * 40)

    report.append(" -> ".join(route))
    report.append(f"Total Route Distance: {route_distance} km")

    report.append("\n5. ALGORITHMS USED")
    report.append("-" * 40)

    report.append("Merge Sort - Parcel prioritization")
    report.append("0/1 Knapsack - Packing optimization")
    report.append("Dijkstra - Shortest path calculation")
    report.append("Nearest Neighbour - Route approximation")

    report.append("\n" + "=" * 55)
    report.append("     DELIVERY PLANNING COMPLETED")
    report.append("=" * 55)

    # STEP 8: SAVE REPORT

    output_folder = Path("outputs")
    output_folder.mkdir(exist_ok=True)

    report_path = (
        output_folder / "courier_delivery_report.txt"
    )

    report_path.write_text(
        "\n".join(report),
        encoding="utf-8"
    )

    print("\nREPORT GENERATED SUCCESSFULLY!")
    print("Saved at:", report_path)

    print("\nSelected Parcels:", len(selected))
    print("Packed Weight:", total_weight, "kg")
    print("Delivery Distance:", route_distance, "km")


if __name__ == "__main__":

    try:
        generate_report()

    except (ValueError, FileNotFoundError, KeyError) as error:
        print("\nREPORT GENERATION ERROR:", error)