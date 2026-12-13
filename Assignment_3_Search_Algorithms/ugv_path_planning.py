import os
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import heapq
import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

print("Libraries imported successfully!")
BASE = Path(__file__).resolve().parent
OUT = BASE / "outputs"
OUT.mkdir(exist_ok=True)
def display(x): print(x.to_string(index=False) if hasattr(x, "to_string") else x)


# Create a 70 x 70 grid environment

grid_size = 70

grid = np.zeros((grid_size, grid_size), dtype=int)

# Starting and goal positions
start = (2, 2)
goal = (67, 67)

# Create static obstacles
grid[10:30, 15:20] = 1
grid[35:55, 25:30] = 1
grid[15:40, 40:45] = 1
grid[50:60, 45:60] = 1
grid[5:15, 50:60] = 1

# Ensure start and goal are free
grid[start] = 0
grid[goal] = 0

print("Grid Size:", grid.shape)
print("Start Position:", start)
print("Goal Position:", goal)
print("Number of Obstacle Cells:", np.sum(grid == 1))
print("Environment created successfully!")

# Visualize the static environment

plt.figure(figsize=(8, 8))

plt.imshow(grid, cmap="binary")

plt.scatter(
    start[1], start[0],
    color="green", s=100,
    label="Start"
)

plt.scatter(
    goal[1], goal[0],
    color="red", s=100,
    label="Goal"
)

plt.title("UGV Static Environment - 70 x 70 Grid")
plt.xlabel("Column")
plt.ylabel("Row")
plt.legend()
plt.savefig(OUT / "ugv_path_planning_19.png", bbox_inches="tight")
plt.close()

# Manhattan distance heuristic

def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


# A* Search Algorithm

def astar(grid, start, goal):

    open_list = [(heuristic(start, goal), 0, start)]
    came_from = {}
    g_score = {start: 0}

    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

    while open_list:

        f, cost, current = heapq.heappop(open_list)

        if cost > g_score[current]:
            continue

        if current == goal:

            path = [current]

            while current in came_from:
                current = came_from[current]
                path.append(current)

            return path[::-1]

        for dr, dc in directions:

            neighbour = (
                current[0] + dr,
                current[1] + dc
            )

            r, c = neighbour

            if (0 <= r < grid.shape[0] and
                0 <= c < grid.shape[1] and
                grid[r, c] == 0):

                new_cost = g_score[current] + 1

                if new_cost < g_score.get(
                    neighbour, float("inf")
                ):

                    came_from[neighbour] = current
                    g_score[neighbour] = new_cost

                    f_score = new_cost + heuristic(
                        neighbour, goal
                    )

                    heapq.heappush(
                        open_list,
                        (f_score, new_cost, neighbour)
                    )

    return None


print("A* algorithm implemented successfully!")

# Execute A* search

static_path = astar(grid, start, goal)

if static_path is not None:

    print("Path found successfully!")
    print("Start Position:", start)
    print("Goal Position:", goal)
    print("Total Path Cells:", len(static_path))
    print("Total Path Cost:", len(static_path) - 1)

else:
    print("No collision-free path found.")

# Visualize the A* shortest path

plt.figure(figsize=(8, 8))

plt.imshow(grid, cmap="binary")

if static_path is not None:

    rows, cols = zip(*static_path)

    plt.plot(
        cols, rows,
        color="blue",
        linewidth=2.5,
        label="A* Shortest Path"
    )

plt.scatter(
    start[1], start[0],
    color="green", s=100,
    label="Start"
)

plt.scatter(
    goal[1], goal[0],
    color="red", s=100,
    label="Goal"
)

plt.title("UGV Static Path Planning Using A*")
plt.xlabel("Column")
plt.ylabel("Row")
plt.legend()
plt.savefig(OUT / "ugv_path_planning_22.png", bbox_inches="tight")
plt.close()

# Validate the generated path

if static_path is not None:

    collision_free = all(
        grid[r, c] == 0 for r, c in static_path
    )

    valid_start = static_path[0] == start
    valid_goal = static_path[-1] == goal

    valid_movement = all(
        heuristic(a, b) == 1
        for a, b in zip(static_path, static_path[1:])
    )

    print("Collision-Free Path:", collision_free)
    print("Correct Start Position:", valid_start)
    print("Correct Goal Position:", valid_goal)
    print("Valid Movement:", valid_movement)

    if all([collision_free, valid_start,
            valid_goal, valid_movement]):

        print("\nPath Validation: PASS")

    else:
        print("\nPath Validation: FAIL")

else:
    print("No path available for validation.")

# Dynamic environment simulation

dynamic_grid = grid.copy()

current_position = start
current_path = astar(dynamic_grid, start, goal)

travelled_path = [start]
replanning_count = 0
dynamic_obstacles = []
steps = 0

while current_position != goal:

    if current_path is None or len(current_path) < 2:
        print("No available path!")
        break

    # Introduce new obstacles during navigation
    if steps in [20, 50]:

        obstacle = current_path[1]

        if obstacle != goal:

            dynamic_grid[obstacle] = 1
            dynamic_obstacles.append(obstacle)

            print("New obstacle detected at:", obstacle)

    # Check whether the remaining path is blocked
    if any(dynamic_grid[cell] == 1
           for cell in current_path[1:]):

        current_path = astar(
            dynamic_grid,
            current_position,
            goal
        )

        replanning_count += 1

        print("Replanning from:", current_position)

        if current_path is None:
            print("No alternative path available!")
            break

    # Move the vehicle
    current_position = current_path[1]
    travelled_path.append(current_position)

    current_path = current_path[1:]
    steps += 1

print("\nGoal Reached:", current_position == goal)
print("Total Steps:", steps)
print("Dynamic Obstacles:", len(dynamic_obstacles))
print("Number of Replanning Operations:", replanning_count)

# Visualize dynamic path planning

plt.figure(figsize=(10, 10))

plt.imshow(grid, cmap="binary")

# Original static path
rows, cols = zip(*static_path)

plt.plot(
    cols, rows,
    color="blue",
    linestyle="--",
    linewidth=2,
    label="Original Static Path"
)

# Actual travelled path
rows, cols = zip(*travelled_path)

plt.plot(
    cols, rows,
    color="orange",
    linewidth=2.5,
    label="Dynamic Path"
)

# Display newly introduced obstacles
for i, (r, c) in enumerate(dynamic_obstacles):

    plt.scatter(
        c, r,
        color="purple",
        marker="s",
        s=100,
        label="Dynamic Obstacle" if i == 0 else None
    )

plt.scatter(
    start[1], start[0],
    color="green", s=100,
    label="Start"
)

plt.scatter(
    goal[1], goal[0],
    color="red", s=100,
    label="Goal"
)

plt.title("UGV Dynamic Path Planning Using A*")
plt.xlabel("Column")
plt.ylabel("Row")
plt.legend()
plt.savefig(OUT / "ugv_path_planning_27.png", bbox_inches="tight")
plt.close()

# Comparison of static and dynamic path planning

comparison_df = pd.DataFrame({
    "Parameter": [
        "Grid Size",
        "Search Algorithm",
        "Heuristic",
        "Dynamic Obstacles",
        "Path Cost",
        "Replanning Operations",
        "Goal Reached"
    ],

    "Static Environment": [
        "70 x 70",
        "A*",
        "Manhattan Distance",
        0,
        len(static_path) - 1,
        0,
        static_path[-1] == goal
    ],

    "Dynamic Environment": [
        "70 x 70",
        "A*",
        "Manhattan Distance",
        len(dynamic_obstacles),
        len(travelled_path) - 1,
        replanning_count,
        current_position == goal
    ]
})

display(comparison_df)

# Test cases for UGV path planning

# Create an unreachable environment
blocked_grid = grid.copy()
blocked_grid[35, :] = 1

test_cases = [
    {
        "Test Case": "Static path exists",
        "Result": static_path is not None
    },
    {
        "Test Case": "Static obstacle avoidance",
        "Result": all(grid[cell] == 0
                      for cell in static_path)
    },
    {
        "Test Case": "Optimal static path cost",
        "Result": len(static_path) - 1 == 130
    },
    {
        "Test Case": "Dynamic obstacle avoidance",
        "Result": all(dynamic_grid[cell] == 0
                      for cell in travelled_path)
    },
    {
        "Test Case": "Dynamic path replanning",
        "Result": replanning_count == 2
    },
    {
        "Test Case": "Goal reached",
        "Result": current_position == goal
    },
    {
        "Test Case": "Unreachable goal",
        "Result": astar(blocked_grid, start, goal) is None
    },
    {
        "Test Case": "Start and goal are same",
        "Result": astar(grid, start, start) == [start]
    }
]

ugv_test_df = pd.DataFrame(test_cases)

ugv_test_df["Result"] = ugv_test_df["Result"].map(
    {True: "PASS", False: "FAIL"}
)

display(ugv_test_df)

print("Total Test Cases:", len(ugv_test_df))
print("Passed:", (ugv_test_df["Result"] == "PASS").sum())
print("Failed:", (ugv_test_df["Result"] == "FAIL").sum())

# Performance comparison

fig, ax = plt.subplots(1, 2, figsize=(12, 5))

environments = ["Static", "Dynamic"]

path_costs = [
    len(static_path) - 1,
    len(travelled_path) - 1
]

replanning = [0, replanning_count]

ax[0].bar(
    environments, path_costs,
    color=["skyblue", "orange"]
)

ax[0].set_title("Path Cost Comparison")
ax[0].set_ylabel("Number of Steps")

ax[1].bar(
    environments, replanning,
    color=["skyblue", "orange"]
)

ax[1].set_title("Replanning Comparison")
ax[1].set_ylabel("Number of Replanning Operations")

plt.tight_layout()
plt.savefig(OUT / "ugv_path_planning_30.png", bbox_inches="tight")
plt.close()
comparison_df.to_csv(OUT / "ugv_comparison.csv", index=False)
ugv_test_df.to_csv(OUT / "ugv_test_results.csv", index=False)
np.savetxt(BASE / "Data" / "static_grid.csv", grid, fmt="%d", delimiter=",")
