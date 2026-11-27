# ==========================================
# MERGE SORT - PARCEL PRIORITIZATION
# Mini-Courier Planner
# ==========================================

def merge_sort(parcels):

    # Base condition
    if len(parcels) <= 1:
        return parcels

    # Divide the list into two halves
    mid = len(parcels) // 2

    left = merge_sort(parcels[:mid])
    right = merge_sort(parcels[mid:])

    # Merge both sorted halves
    return merge(left, right)


def merge(left, right):

    result = []
    i = 0
    j = 0

    # Compare deadlines and priorities
    while i < len(left) and j < len(right):

        parcel1 = left[i]
        parcel2 = right[j]

        key1 = (parcel1["deadline"], -parcel1["priority"])
        key2 = (parcel2["deadline"], -parcel2["priority"])

        if key1 <= key2:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Add remaining elements
    result.extend(left[i:])
    result.extend(right[j:])

    return result


# ==========================================
# TESTING
# ==========================================

if __name__ == "__main__":

    parcels = [
        {"id": "P1", "weight": 4, "priority": 9, "deadline": "12:00"},
        {"id": "P2", "weight": 2, "priority": 7, "deadline": "11:00"},
        {"id": "P3", "weight": 5, "priority": 10, "deadline": "14:00"},
        {"id": "P4", "weight": 3, "priority": 8, "deadline": "13:00"},
        {"id": "P5", "weight": 6, "priority": 6, "deadline": "16:00"}
    ]

    sorted_parcels = merge_sort(parcels)

    print("\n===== SORTED PARCELS =====")

    for parcel in sorted_parcels:
        print(parcel)