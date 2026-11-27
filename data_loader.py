import csv
from pathlib import Path
from datetime import datetime


def load_parcels(filename="data/parcels.csv"):

    if not Path(filename).exists():
        raise FileNotFoundError(filename)

    parcels = []

    required = {
        "parcel_id", "weight", "priority",
        "deadline", "destination"
    }

    with open(filename, "r", newline="") as file:

        reader = csv.DictReader(file)

        if not required.issubset(reader.fieldnames or []):
            raise ValueError("Invalid parcel CSV columns")

        for number, row in enumerate(reader, start=2):

            try:
                parcel_id = row["parcel_id"].strip()
                weight = float(row["weight"])
                priority = int(row["priority"])
                deadline = row["deadline"].strip()
                destination = row["destination"].strip()

                if not parcel_id or not destination:
                    raise ValueError("Empty parcel ID or destination")

                if weight <= 0:
                    raise ValueError("Weight must be positive")

                if not 1 <= priority <= 10:
                    raise ValueError("Priority must be 1 to 10")

                datetime.strptime(deadline, "%H:%M")

                parcels.append({
                    "id": parcel_id,
                    "weight": weight,
                    "priority": priority,
                    "deadline": deadline,
                    "destination": destination
                })

            except (ValueError, TypeError) as error:
                raise ValueError(
                    f"Parcel CSV row {number}: {error}"
                )

    if not parcels:
        raise ValueError("No parcels found")

    if len({p["id"] for p in parcels}) != len(parcels):
        raise ValueError("Duplicate parcel IDs")

    return parcels


def load_graph(filename="data/locations.csv"):

    if not Path(filename).exists():
        raise FileNotFoundError(filename)

    graph = {}

    with open(filename, "r", newline="") as file:

        reader = csv.DictReader(file)

        required = {"source", "destination", "distance"}

        if not required.issubset(reader.fieldnames or []):
            raise ValueError("Invalid locations CSV columns")

        for number, row in enumerate(reader, start=2):

            source = row["source"].strip()
            destination = row["destination"].strip()
            distance = float(row["distance"])

            if not source or not destination:
                raise ValueError(f"Empty location at row {number}")

            if source == destination or distance <= 0:
                raise ValueError(f"Invalid road at row {number}")

            graph.setdefault(source, {})
            graph.setdefault(destination, {})

            graph[source][destination] = distance
            graph[destination][source] = distance

    if "Warehouse" not in graph:
        raise ValueError("Warehouse missing from graph")

    return graph


if __name__ == "__main__":

    try:
        parcels = load_parcels()
        graph = load_graph()

        print("Parcel records:", len(parcels))
        print("Locations:", len(graph))
        print("All input validations passed!")

    except (ValueError, FileNotFoundError) as error:
        print("DATA ERROR:", error)