# Assignment 3 – Search Algorithms

## Aim
Study uninformed and informed search, heuristic concepts, Dijkstra's algorithm and UGV path planning using A* in static and dynamic environments.

## Contents
- `Assignment_3_Search_Algorithms.ipynb`: original complete notebook (Parts A–E).
- `Search_Theory.md`: theory from the notebook.
- `dijkstra.py`: weighted Indian city graph, shortest paths and NetworkX verification.
- `ugv_path_planning.py`: 70 × 70 grid, Manhattan heuristic, A* and dynamic obstacle replanning.
- `Data/`: sample city distances and simulated static grid.
- `outputs/`: generated graphs, comparisons and test results.

## Run
From this folder:
```bash
pip install -r requirements.txt
python app.py
```

## Results
Dijkstra: Hyderabad → Nagpur → Delhi, 1550 km on the sample graph; 5/5 tests passed. Distances are illustrative, not verified road distances.

UGV: 575 static obstacle cells; start (2, 2), goal (67, 67). Both static and dynamic simulations reached the goal in 130 steps. Two new obstacles triggered two replanning operations. All eight UGV tests passed.

## Visualizations
![City shortest path](outputs/dijkstra_14.png)
![Static path](outputs/ugv_path_planning_22.png)
![Dynamic path](outputs/ugv_path_planning_27.png)
![Performance comparison](outputs/ugv_path_planning_30.png)

## Limitations
The UGV environment is simulated, with four-directional movement and scripted obstacle changes; it is not a physical robot implementation. The Python scripts preserve the notebook algorithms, with changes to save plots and tables and replace notebook display calls.
