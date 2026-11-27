# ==========================================
# PERFORMANCE TESTING AND ANALYSIS
# MINI-COURIER PLANNER
# ==========================================

import random
import time
import csv
from pathlib import Path

from algorithms.sorting import merge_sort
from algorithms.knapsack import knapsack
from algorithms.dijkstra import dijkstra
from algorithms.nearest_neighbour import (
    create_distance_matrix,
    nearest_neighbour
)


random.seed(42)


# Measure average execution time
def measure_time(function, repetitions=3):

    total_time = 0

    for _ in range(repetitions):

        start = time.perf_counter()

        function()

        end = time.perf_counter()

        total_time += end - start

    return total_time / repetitions


# Generate sample parcels
def generate_parcels(size):

    parcels = []

    for i in range(size):

        parcels.append({
            "id": f"P{i}",
            "weight": random.randint(1, 10),
            "priority": random.randint(1, 10),
            "deadline": f"{random.randint(8, 18):02d}:00"
        })

    return parcels


# Generate a connected weighted graph
def generate_graph(size):

    graph = {}

    nodes = [f"L{i}" for i in range(size)]

    for node in nodes:
        graph[node] = {}

    for i in range(size):

        for j in range(i + 1, size):

            distance = random.randint(1, 20)

            graph[nodes[i]][nodes[j]] = distance
            graph[nodes[j]][nodes[i]] = distance

    return graph


# Main performance testing
def run_performance_tests():

    results = []

    print("\n===== PERFORMANCE TESTING =====")

    # --------------------------------
    # 1. MERGE SORT TEST
    # --------------------------------

    print("\n1. MERGE SORT")

    for size in [100, 500, 1000]:

        parcels = generate_parcels(size)

        execution_time = measure_time(
            lambda: merge_sort(parcels)
        )

        results.append([
            "Merge Sort", size, execution_time
        ])

        print(
            f"Parcels: {size} | "
            f"Time: {execution_time:.8f} seconds"
        )

    # --------------------------------
    # 2. KNAPSACK TEST
    # --------------------------------

    print("\n2. KNAPSACK DP")

    for size in [100, 200, 300]:

        parcels = generate_parcels(size)

        execution_time = measure_time(
            lambda: knapsack(parcels, 50)
        )

        results.append([
            "Knapsack", size, execution_time
        ])

        print(
            f"Parcels: {size} | "
            f"Time: {execution_time:.8f} seconds"
        )

    # --------------------------------
    # 3. DIJKSTRA TEST
    # --------------------------------

    print("\n3. DIJKSTRA")

    for size in [10, 20, 30]:

        graph = generate_graph(size)

        execution_time = measure_time(
            lambda: dijkstra(graph, "L0")
        )

        results.append([
            "Dijkstra", size, execution_time
        ])

        print(
            f"Locations: {size} | "
            f"Time: {execution_time:.8f} seconds"
        )

    # --------------------------------
    # 4. NEAREST NEIGHBOUR TEST
    # --------------------------------

    print("\n4. NEAREST NEIGHBOUR")

    for size in [10, 20, 30]:

        graph = generate_graph(size)

        def run_route():

            matrix = create_distance_matrix(graph)

            return nearest_neighbour(matrix, "L0")

        execution_time = measure_time(run_route)

        results.append([
            "Nearest Neighbour", size, execution_time
        ])

        print(
            f"Locations: {size} | "
            f"Time: {execution_time:.8f} seconds"
        )

    # --------------------------------
    # 5. SAVE RESULTS TO CSV
    # --------------------------------

    output_folder = Path("outputs")
    output_folder.mkdir(exist_ok=True)

    file_path = output_folder / "runtime_results.csv"

    with open(file_path, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Algorithm",
            "Input Size",
            "Average Time (seconds)"
        ])

        writer.writerows(results)

    print("\n===== TESTING COMPLETED =====")
    print("Results saved to:", file_path)


if __name__ == "__main__":
    run_performance_tests()