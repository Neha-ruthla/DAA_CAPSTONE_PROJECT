# ==========================================
# 0/1 KNAPSACK USING DYNAMIC PROGRAMMING
# MINI-COURIER PLANNER
# ==========================================

def knapsack(parcels, capacity):

    n = len(parcels)

    # Create DP table
    dp = [[0 for _ in range(capacity + 1)]
          for _ in range(n + 1)]

    # Fill DP table
    for i in range(1, n + 1):

        weight = parcels[i - 1]["weight"]
        priority = parcels[i - 1]["priority"]

        for w in range(1, capacity + 1):

            if weight <= w:

                include = priority + dp[i - 1][w - weight]
                exclude = dp[i - 1][w]

                dp[i][w] = max(include, exclude)

            else:
                dp[i][w] = dp[i - 1][w]

    # Find selected parcels
    selected = []
    w = capacity

    for i in range(n, 0, -1):

        if dp[i][w] != dp[i - 1][w]:

            selected.append(parcels[i - 1])
            w -= parcels[i - 1]["weight"]

    selected.reverse()

    return selected, dp[n][capacity]


# ==========================================
# TESTING
# ==========================================

if __name__ == "__main__":

    parcels = [
        {"id": "P1", "weight": 4, "priority": 9},
        {"id": "P2", "weight": 2, "priority": 7},
        {"id": "P3", "weight": 5, "priority": 10},
        {"id": "P4", "weight": 3, "priority": 8},
        {"id": "P5", "weight": 6, "priority": 6}
    ]

    capacity = 10

    selected, total_priority = knapsack(parcels, capacity)

    print("\n===== OPTIMIZED PACKING PLAN =====")

    total_weight = 0

    for parcel in selected:

        print(
            parcel["id"],
            "| Weight:", parcel["weight"],
            "| Priority:", parcel["priority"]
        )

        total_weight += parcel["weight"]

    print("\nVehicle Capacity:", capacity, "kg")
    print("Total Weight:", total_weight, "kg")
    print("Total Priority:", total_priority)