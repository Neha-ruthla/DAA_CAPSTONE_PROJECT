# 🚚 RouteWise – A DAA-Based Intelligent Courier Planning and Optimization System(Title Of The Project)

## 1. Project Overview

Mini Courier Planner is an intelligent courier planning system developed using Python and Data Structures & Algorithms.

The system optimizes parcel selection, packing and delivery routing using sorting, dynamic programming, graph algorithms and approximation techniques.

It helps simulate an intelligent courier service by generating an optimized packing plan and an approximate delivery route.

## 2. Problem Statement

Courier companies need to deliver multiple parcels while considering:

- Parcel priorities
- Vehicle weight capacity
- Shortest delivery distances
- Efficient delivery routes
- Computational performance

This project uses DAA techniques to solve these planning problems.

## 3. Project Objectives

- Prioritize parcels using Merge Sort.
- Select valuable parcels using 0/1 Knapsack.
- Calculate shortest paths using Dijkstra's Algorithm.
- Generate delivery routes using Nearest Neighbour approximation.
- Measure algorithm execution time.
- Generate automatic delivery reports.

## 4. Technologies Used

- Python 3
- CSV
- Matplotlib
- VS Code

## 5. Algorithms Implemented

### A. Merge Sort

Purpose: Sort parcels based on their prioritization criteria.

Time Complexity:
- Best Case: O(n log n)
- Average Case: O(n log n)
- Worst Case: O(n log n)

### B. 0/1 Knapsack

Purpose: Select parcels to maximize total priority without exceeding vehicle capacity.

Technique: Dynamic Programming.

Time Complexity: O(n × W)

Where:
- n = Number of parcels
- W = Vehicle capacity in integer weight units

### C. Dijkstra's Algorithm

Purpose: Calculate shortest distances from the warehouse to other delivery locations.

Technique: Greedy Graph Algorithm.

Time complexity depends on the graph representation and implementation.

### D. Nearest Neighbour

Purpose: Generate an approximate delivery route visiting selected destinations and returning to the warehouse.

Technique: Approximation Algorithm for the Travelling Salesperson Problem.

The algorithm does not guarantee the globally optimal route.

## 6. Project Structure

RouteWise/
│
├── algorithms/
│   ├── __init__.py
│   ├── sorting.PY
│   ├── knapsack.py
│   ├── dijkstra.py
│   └── nearest_neighbour.py
│
├── data/
│   ├── parcels.csv
│   └── locations.csv
│
├── outputs/
│   ├── runtime_results.csv
│   ├── courier_delivery_report.txt
│   ├── merge_sort_runtime.png
│   ├── knapsack_runtime.png
│   ├── dijkstra_runtime.png
│   └── nearest_neighbour_runtime.png
│
├── .gitignore
├── main.py
├── data_loader.py
├── performance.py
├── plot_performance.py
├── report_generator.py
├── final_validation.py
├── edge_case_tests.py
├── test_algorithms.py
├── requirements.txt
└── README.md
## 7. Installation and Setup

### Step 1: Install Python

Install Python 3 on your computer.

### Step 2: Install Dependencies

Open the terminal and execute:

pip install -r requirements.txt

### Step 3: Run the Application

python main.py

Enter the vehicle capacity when requested.

### Step 4: Generate Delivery Report

python report_generator.py

### Step 5: Run Validation

python final_validation.py

### Step 6: Run Edge Case Tests

python edge_case_tests.py

### Step 7: Generate Performance Results

python performance.py

### Step 8: Generate Performance Graphs

python plot_performance.py

## 8. Input Dataset

### Parcels Dataset

Contains:
- Parcel ID
- Weight
- Priority
- Deadline
- Destination

### Locations Dataset

Contains:
- Source location
- Destination location
- Road distance

## 9. Output

The system generates:

- Prioritized parcel list
- Optimized packing plan
- Shortest path distances
- Approximate delivery route
- Total route distance
- Algorithm performance results
- Runtime comparison graphs
- Automatic delivery report

## 10. Testing

The project includes:

- Algorithm testing
- CSV input validation
- End-to-end validation
- Edge-case testing
- Performance testing


## 11. Limitations

- Nearest Neighbour provides an approximate route, not necessarily the optimal route.
- Knapsack currently uses integer parcel weights.
- The road network and parcel information are based on the supplied CSV datasets.
- The system is a prototype and does not use live GPS or real-time traffic information.

## 12. Future Scope

- Real-time GPS integration
- Live traffic-based route optimization
- Graphical user interface
- Multiple vehicle support
- Database integration
- Delivery status tracking

## 13. Conclusion

Mini Courier Planner demonstrates how Data Structures and Algorithms can solve practical courier planning problems.

By integrating sorting, dynamic programming, graph algorithms and approximation techniques, the system provides an intelligent approach to parcel prioritization, packing and delivery route planning.
