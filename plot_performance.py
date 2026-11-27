# ==========================================
# RUNTIME VISUALIZATION
# MINI-COURIER PLANNER
# ==========================================

import csv
from pathlib import Path
import matplotlib.pyplot as plt

# Read performance results
csv_file = Path("outputs/runtime_results.csv")
output_folder = Path("outputs")

if not csv_file.exists():
    raise FileNotFoundError(
        "runtime_results.csv not found. Run performance.py first."
    )

algorithm_data = {}

with open(csv_file, "r", newline="") as file:

    reader = csv.DictReader(file)

    for row in reader:

        algorithm = row["Algorithm"]

        if algorithm not in algorithm_data:
            algorithm_data[algorithm] = {
                "sizes": [],
                "times": []
            }

        algorithm_data[algorithm]["sizes"].append(
            int(row["Input Size"])
        )

        algorithm_data[algorithm]["times"].append(
            float(row["Average Time (seconds)"])
        )


# Create a separate chart for each algorithm
for algorithm, values in algorithm_data.items():

    sizes = values["sizes"]
    times = values["times"]

    plt.figure(figsize=(8, 5))

    plt.plot(
        sizes,
        times,
        marker="o",
        linewidth=2,
        label=algorithm
    )

    plt.title(algorithm + " - Runtime Analysis")
    plt.xlabel("Input Size")
    plt.ylabel("Execution Time (seconds)")

    plt.grid(True)
    plt.legend()

    # Save graph
    filename = (
        algorithm.lower().replace(" ", "_")
        + "_runtime.png"
    )

    plt.savefig(output_folder / filename, dpi=300)

    print("Graph saved:", filename)

    plt.close()

print("\nAll runtime graphs generated successfully!")