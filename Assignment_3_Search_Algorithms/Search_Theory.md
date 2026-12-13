## Search Algorithms

## Aim

To study and compare uninformed and informed search algorithms, understand heuristic search techniques, implement Dijkstra's shortest path algorithm between Indian cities, and develop path planning algorithms for an Unmanned Ground Vehicle (UGV) in static and dynamic environments.

## Objectives

- To study different uninformed search techniques.
- To compare search algorithms based on completeness, optimality, time complexity and space complexity.
- To explore informed search techniques and their applications.
- To understand satisficing search, admissible heuristics, heuristic formulation and generation of heuristics from subproblems.
- To implement Dijkstra's algorithm for finding shortest paths between Indian cities.
- To implement UGV path planning in static and dynamic environments.
- To visualize and evaluate the results of search algorithms.

## Introduction

Search algorithms are fundamental techniques in Artificial Intelligence used to find solutions to problems by exploring possible states.

Search techniques are broadly classified into uninformed search and informed search. Uninformed search algorithms explore the search space without additional knowledge about the goal, whereas informed search algorithms use heuristic information to guide the search process.

Search algorithms are widely used in route optimization, robotics, navigation systems, game playing and automated planning.

In this assignment, different search techniques are studied and implemented using Python, with applications in shortest path calculation and autonomous vehicle navigation.

## Part A – Uninformed Search Techniques

Uninformed search, also known as blind search, is a search technique that explores the state space without using heuristic information about the goal. It uses the initial state, available actions, path cost and goal test to find a solution.

### 1. Breadth-First Search (BFS)

Breadth-First Search explores nodes level by level, starting from the initial state. It uses a First-In-First-Out (FIFO) queue.

- Completeness: Yes, with a finite branching factor.
- Optimality: Yes, when all step costs are equal.
- Time Complexity: O(b^d)
- Space Complexity: O(b^d)
- Application: Finding the shortest path in an unweighted graph.

### 2. Depth-First Search (DFS)

Depth-First Search explores the deepest available node before backtracking. It uses a Last-In-First-Out (LIFO) stack.

- Completeness: No, in infinite search spaces.
- Optimality: No.
- Time Complexity: O(b^m)
- Space Complexity: O(bm)
- Application: Maze solving and topological sorting.

### 3. Uniform Cost Search (UCS)

Uniform Cost Search expands the node with the lowest cumulative path cost. It uses a priority queue.

- Completeness: Yes, when step costs are bounded below by a positive constant.
- Optimality: Yes, under the same cost assumption.
- Time Complexity: O(b^(1 + floor(C*/ε)))
- Space Complexity: O(b^(1 + floor(C*/ε)))
- Application: Finding minimum-cost routes in weighted graphs.

### 4. Depth-Limited Search (DLS)

Depth-Limited Search is a modified version of DFS that restricts exploration to a predefined depth limit.

- Completeness: Yes, if the goal is within the depth limit and the branching factor is finite.
- Optimality: No, in general.
- Time Complexity: O(b^l)
- Space Complexity: O(bl)
- Application: Searching within a restricted depth.

### 5. Iterative Deepening Search (IDS)

Iterative Deepening Search repeatedly performs Depth-Limited Search by gradually increasing the depth limit until the goal is found.

- Completeness: Yes, with a finite branching factor.
- Optimality: Yes, when step costs are equal.
- Time Complexity: O(b^d)
- Space Complexity: O(bd)
- Application: Large search spaces where the goal depth is unknown.

### 6. Bidirectional Search

Bidirectional Search performs two simultaneous searches, one from the initial state and another from the goal state. The search terminates when the two searches meet under a suitable termination condition.

- Completeness: Yes, when both directions use BFS with finite branching.
- Optimality: Yes, for equal step costs with correct termination.
- Time Complexity: O(b^(d/2))
- Space Complexity: O(b^(d/2))
- Application: Route finding when both the initial and goal states are known and reverse search is possible.

## Comparison of Uninformed Search Algorithms

| Algorithm | Completeness | Optimality | Time Complexity | Space Complexity |
|---|---|---|---|---|
| BFS | Yes | Equal step costs | O(b^d) | O(b^d) |
| DFS | No, in general | No | O(b^m) | O(bm) |
| UCS | Yes* | Yes* | O(b^(1+floor(C*/ε))) | O(b^(1+floor(C*/ε))) |
| DLS | If l ≥ d | No, in general | O(b^l) | O(bl) |
| IDS | Yes | Equal step costs | O(b^d) | O(bd) |
| Bidirectional | Yes** | Equal step costs** | O(b^(d/2)) | O(b^(d/2)) |

### Notations

- b = Branching factor.
- d = Depth of the shallowest goal node.
- m = Maximum depth of the search tree.
- l = Predefined depth limit.
- C* = Cost of the optimal solution.
- ε = Positive lower bound on step cost.

*UCS assumes step costs are bounded below by a positive constant.

**Bidirectional search assumes suitable forward and reverse BFS searches and correct termination.

The complexity values represent standard theoretical search-tree bounds.

### Observation

BFS is suitable for finding shortest paths when step costs are equal. DFS requires less memory but does not guarantee an optimal solution. UCS is suitable for weighted graphs. IDS combines the completeness of BFS with the memory efficiency of DFS. Bidirectional Search can significantly reduce the search space when reverse search is possible.

## Part B – Informed Search Techniques

Informed search, also known as heuristic search, uses additional knowledge about the problem to guide the search towards the goal. It uses a heuristic function h(n) to estimate the cost of reaching the goal from the current node.

### 1. Greedy Best-First Search

Greedy Best-First Search expands the node that appears closest to the goal based on the heuristic function.

Evaluation function: f(n) = h(n)

- Uses a priority queue.
- Does not generally guarantee an optimal solution.
- Can reduce unnecessary exploration.
- Application: Route finding and robot navigation.

### 2. A* Search Algorithm

A* combines the actual path cost and the estimated cost to reach the goal.

Evaluation function: f(n) = g(n) + h(n)

Where:

- g(n) = Actual cost from the initial node to the current node.
- h(n) = Estimated cost from the current node to the goal.
- f(n) = Estimated total path cost.

A* guarantees an optimal solution under suitable conditions, such as an admissible heuristic for tree search or a consistent heuristic for standard graph search.

Application: GPS navigation, robotics and game path planning.

### 3. Beam Search

Beam Search explores only a fixed number of promising nodes at each level. The number of retained nodes is called the beam width.

- Reduces memory consumption.
- May discard the optimal solution.
- Does not generally guarantee completeness or optimality.
- Application: Machine translation, speech recognition and natural language processing.

### 4. Recursive Best-First Search (RBFS)

RBFS is a memory-efficient informed search algorithm that uses recursion and an evaluation-cost limit to explore promising paths.

- Uses less memory than standard A*.
- Backtracks when a path exceeds its evaluation limit.
- Can find an optimal solution with an admissible heuristic under suitable search conditions.
- Application: Large search spaces and memory-constrained planning.

### 5. Iterative Deepening A* (IDA*)

IDA* combines iterative deepening with the evaluation function of A*.

Evaluation function: f(n) = g(n) + h(n)

Instead of using a depth limit, IDA* uses an evaluation-cost threshold that gradually increases until a solution is found.

- Requires relatively low memory.
- Can provide an optimal solution using an admissible heuristic under suitable conditions.
- Application: Sliding tile puzzles and combinatorial optimization.

### 6. Weighted A* Search

Weighted A* assigns additional importance to the heuristic function to guide the search more aggressively towards the goal.

Evaluation function: f(n) = g(n) + w × h(n)

Where w is the heuristic weight, usually greater than 1.

- Can reduce search time.
- May sacrifice optimality for faster execution.
- Application: Real-time robotics and autonomous vehicle navigation.

### 7. Dijkstra's Algorithm

Dijkstra's algorithm finds the shortest paths from a source node to other nodes in a weighted graph with non-negative edge costs.

Evaluation function: f(n) = g(n)

Dijkstra's algorithm does not use heuristic information and is therefore an uninformed shortest-path algorithm. It is included here for comparison with informed search techniques.

Application: Road networks, network routing and transportation planning.

## Comparison of Informed Search Techniques

| Algorithm | Evaluation Function | Optimality | Application |
|---|---|---|---|
| Greedy Best-First | f(n) = h(n) | No, in general | Navigation |
| A* | f(n) = g(n) + h(n) | Yes, under suitable conditions | Shortest path planning |
| Beam Search | Heuristic-based ranking | No, in general | Machine translation |
| RBFS | f(n) = g(n) + h(n) | Yes, under suitable conditions | Memory-efficient search |
| IDA* | f(n) = g(n) + h(n) | Yes, under suitable conditions | Puzzle solving |
| Weighted A* | f(n) = g(n) + w × h(n) | Not guaranteed | Real-time planning |

### Observation

Informed search algorithms use heuristic information to guide exploration towards the goal. A* provides a balance between actual path cost and estimated remaining cost. Beam Search reduces memory requirements, while RBFS and IDA* are useful in memory-constrained environments. Weighted A* prioritizes faster solution discovery over guaranteed optimality.

## Part C – Heuristic Search Concepts

### 1. Satisficing Search

Satisficing search aims to find a satisfactory or acceptable solution rather than necessarily finding the optimal solution.

It is useful when finding the optimal solution requires excessive computational time or resources.

Characteristics:

- Focuses on finding an acceptable solution.
- Reduces computational time and resource requirements.
- Does not necessarily guarantee optimality.
- Useful in real-time decision-making.

Example: An autonomous vehicle selects a safe and reasonably short route instead of spending additional time finding the shortest possible route.

Applications:

- Autonomous vehicle navigation.
- Automated planning.
- Real-time decision-making.
- Robotics.

### 2. Admissible Heuristics

A heuristic is admissible if it never overestimates the actual minimum cost of reaching the goal.

Mathematically:

0 ≤ h(n) ≤ h*(n)

Where:

- h(n) = Estimated cost from the current node to the goal.
- h*(n) = Actual minimum cost from the current node to the goal.

An admissible heuristic helps A* search find an optimal solution under suitable search conditions.

Example:

If the actual shortest road distance between two cities is 150 km and the straight-line distance is 120 km, the straight-line distance is an admissible heuristic for distance-based route planning.

### 3. Heuristic Formulation

Heuristic formulation is the process of designing a function that estimates the cost of reaching the goal from the current state.

Common heuristic functions include:

**a. Manhattan Distance**

Used in grid-based environments where movement is restricted to horizontal and vertical directions.

$$
h(n)=|x_n-x_g|+|y_n-y_g|
$$

**b. Euclidean Distance**

Represents the straight-line distance between two points.

$$
h(n)=\sqrt{(x_n-x_g)^2+(y_n-y_g)^2}
$$

**c. Misplaced Tiles Heuristic**

Counts the number of tiles that are not in their correct positions in a sliding tile puzzle, excluding the blank tile.

A good heuristic should be computationally efficient and provide useful estimates of the remaining cost.

### 4. Generation of Heuristics from Subproblems

Complex search problems can be simplified into smaller or relaxed subproblems. The optimal solution costs of these subproblems can be used to construct heuristic estimates for the original problem.

Common methods include:

**a. Relaxed Problems**

Remove certain constraints from the original problem to make it easier to solve.

Example: In robot navigation, ignoring obstacles provides a lower-bound estimate of the actual path cost.

**b. Problem Decomposition**

Divide a complex problem into smaller subproblems and calculate heuristic estimates for each subproblem.

**c. Pattern Databases**

Precompute and store optimal solution costs for abstract subproblems. These stored values are used as heuristic estimates during search.

**d. Combining Heuristics**

Multiple admissible heuristics can be combined using their maximum value.

$$
h(n)=\max(h_1(n),h_2(n),...,h_k(n))
$$

The maximum of admissible heuristics remains admissible. Summation is also possible when the subproblem costs are appropriately partitioned to avoid double-counting.

### Observation

Heuristic functions improve search efficiency by guiding algorithms towards promising states. Admissible heuristics support optimal search, while satisficing search prioritizes acceptable solutions within available computational resources.

## Part D – Implementation of Dijkstra's Algorithm

### Aim

To implement Dijkstra's algorithm for finding the shortest path between Indian cities using a weighted graph.

### Methodology

Indian cities are represented as nodes, and the distances between connected cities are represented as weighted edges.

Dijkstra's algorithm selects the node with the minimum cumulative distance and updates the distances of its neighbouring nodes until the shortest path is determined.

### Algorithm

1. Initialize the distance of the source city to zero.
2. Initialize the distance of all other cities to infinity.
3. Insert the source city into a priority queue.
4. Select the city with the minimum cumulative distance.
5. Calculate the distance to each neighbouring city.
6. Update the distance if a shorter path is found.
7. Repeat the process until all reachable cities are explored.
8. Reconstruct the shortest path using predecessor information.

### Time Complexity

O((V + E) log V) using an adjacency list and a binary heap priority queue.

### Space Complexity

O(V + E), including