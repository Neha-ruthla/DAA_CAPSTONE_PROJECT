# ==========================================
# NEAREST NEIGHBOUR TSP APPROXIMATION
# MINI-COURIER PLANNER
# ==========================================

from .dijkstra import dijkstra


# Step 1: Calculate shortest distances
# between every pair of locations

def create_distance_matrix(graph):

    distance_matrix = {}

    for location in graph:

        distance_matrix[location] = dijkstra(
            graph, location
        )

    return distance_matrix


# Step 2: Apply Nearest Neighbour Algorithm

def nearest_neighbour(distance_matrix, start):

    unvisited = set(distance_matrix.keys())

    # Starting location
    current = start

    route = [start]

    unvisited.remove(start)

    total_distance = 0

    # Visit nearest unvisited location
    while unvisited:

        next_location = min(
            unvisited,
            key=lambda location: distance_matrix[current][location]
        )

        distance = distance_matrix[current][next_location]

        if distance == float("inf"):
            raise ValueError("Some locations are unreachable.")

        total_distance += distance

        route.append(next_location)

        unvisited.remove(next_location)

        current = next_location

    # Return to warehouse
    return_distance = distance_matrix[current][start]

    if return_distance == float("inf"):
        raise ValueError("Cannot return to starting location.")

    total_distance += return_distance

    route.append(start)

    return route, total_distance


# ==========================================
# TESTING
# ==========================================

if __name__ == "__main__":

    # Courier road network
    graph = {

        "Warehouse": {"A": 4, "B": 2},

        "A": {
            "Warehouse": 4,
            "B": 1,
            "C": 5
        },

        "B": {
            "Warehouse": 2,
            "A": 1,
            "C": 8,
            "D": 10
        },

        "C": {
            "A": 5,
            "B": 8,
            "D": 2,
            "E": 6
        },

        "D": {
            "B": 10,
            "C": 2,
            "E": 3
        },

        "E": {
            "C": 6,
            "D": 3
        }
    }

    # Calculate shortest distances
    distance_matrix = create_distance_matrix(graph)

    # Generate delivery route
    route, total_distance = nearest_neighbour(
        distance_matrix, "Warehouse"
    )

    # Display results
    print("\n===== OPTIMIZED DELIVERY ROUTE =====")

    print(" -> ".join(route))

    print("\nTotal Delivery Distance:",
          total_distance, "km")

    print("Total Locations Visited:",
          len(route) - 2)