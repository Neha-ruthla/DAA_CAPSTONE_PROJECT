# ==========================================
# DIJKSTRA'S SHORTEST PATH ALGORITHM
# MINI-COURIER PLANNER
# ==========================================

def dijkstra(graph, start):

    # Store shortest distances
    distances = {}

    # Store visited locations
    visited = set()

    # Initially, distance to every node is infinity
    for node in graph:
        distances[node] = float("inf")

    # Distance from starting node to itself is zero
    distances[start] = 0

    # Process all locations
    while len(visited) < len(graph):

        # Find unvisited node with minimum distance
        current = None
        minimum = float("inf")

        for node in graph:

            if node not in visited and distances[node] < minimum:
                minimum = distances[node]
                current = node

        # Stop if remaining nodes are unreachable
        if current is None:
            break

        visited.add(current)

        # Check neighbouring locations
        for neighbour, weight in graph[current].items():

            if neighbour not in visited:

                new_distance = distances[current] + weight

                if new_distance < distances[neighbour]:
                    distances[neighbour] = new_distance

    return distances


# ==========================================
# TESTING
# ==========================================

if __name__ == "__main__":

    # Weighted undirected graph
    graph = {
        "Warehouse": {"A": 4, "B": 2},
        "A": {"Warehouse": 4, "B": 1, "C": 5},
        "B": {"Warehouse": 2, "A": 1, "C": 8, "D": 10},
        "C": {"A": 5, "B": 8, "D": 2, "E": 6},
        "D": {"B": 10, "C": 2, "E": 3},
        "E": {"C": 6, "D": 3}
    }

    start = "Warehouse"

    shortest_distances = dijkstra(graph, start)

    print("\n===== DIJKSTRA SHORTEST PATH =====")
    print("Starting Location:", start)

    for location, distance in shortest_distances.items():

        print(location, ":", distance, "km")