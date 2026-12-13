# AC-3 and Graph Coloring of Telangana Districts

## Aim

To implement the Arc Consistency Algorithm (AC-3) and solve the graph coloring problem for all 33 districts of Telangana using Constraint Satisfaction Problem techniques.

## Objectives

- Understand the fundamentals of Constraint Satisfaction Problems.
- Study and implement the AC-3 algorithm.
- Represent Telangana districts as an undirected graph.
- Define variables, domains and constraints for graph coloring.
- Apply arc consistency to reduce inconsistent domain values.
- Use backtracking search to obtain a valid coloring solution.
- Ensure that no two neighbouring districts have the same color.
- Visualize the colored district graph.
- Validate the solution using appropriate test cases.

## Introduction

Constraint Satisfaction Problems (CSPs) are an important class of problems in Artificial Intelligence in which a solution must satisfy a given set of constraints.

Graph coloring is a common application of CSPs, where colors are assigned to graph vertices such that no two adjacent vertices have the same color.

In this assignment, the 33 districts of Telangana are represented as vertices, and shared district boundaries are represented as edges.

The AC-3 algorithm is used to enforce arc consistency by eliminating inconsistent values from variable domains. Backtracking search is used to assign colors while satisfying all adjacency constraints.

The implementation demonstrates the application of constraint satisfaction techniques in geographical map coloring, resource allocation and scheduling problems.

## 1. Constraint Satisfaction Problem (CSP)

A Constraint Satisfaction Problem is a mathematical problem in which values must be assigned to a set of variables while satisfying predefined constraints.

### Components of CSP

**Variables (X):**

The entities to which values must be assigned. In this assignment, the variables are the 33 districts of Telangana.

**Domains (D):**

The possible values that can be assigned to each variable.

D = {Red, Green, Blue, Yellow}

**Constraints (C):**

The conditions that must be satisfied by the assigned values.

For any two neighbouring districts Xᵢ and Xⱼ:

$$
X_i \neq X_j
$$

### Mathematical Representation

A CSP is represented as:

$$
CSP=(X,D,C)
$$

Where:

- X represents the set of variables.
- D represents the set of domains.
- C represents the set of constraints.

### Applications of CSP

- Geographical map coloring.
- Examination scheduling.
- Sudoku puzzles.
- Resource allocation.
- Employee scheduling.
- Timetable generation.

### Graph Coloring as a CSP

Each district is represented as a vertex in an undirected graph. An edge connects two districts that share a boundary.

The objective is to assign colors to all vertices such that no two connected vertices have the same color.

## 2. Arc Consistency Algorithm (AC-3)

AC-3 is a constraint propagation algorithm used to enforce arc consistency in Constraint Satisfaction Problems.

It removes values from variable domains that do not satisfy the constraints between neighbouring variables.

### Arc Consistency

An arc (Xᵢ, Xⱼ) is consistent if every value in the domain of Xᵢ has at least one compatible value in the domain of Xⱼ that satisfies the constraint.

### Working of AC-3

1. Initialize a queue containing all directed arcs.
2. Remove an arc (Xᵢ, Xⱼ) from the queue.
3. Check whether every value in the domain of Xᵢ has a compatible value in the domain of Xⱼ.
4. Remove inconsistent values from the domain of Xᵢ.
5. If the domain becomes empty, return failure.
6. If the domain is modified, add the affected neighbouring arcs back into the queue.
7. Repeat until the queue becomes empty.
8. Return success if all arcs are consistent.

### Pseudocode

```text
AC3(CSP):

    queue = all directed arcs

    while queue is not empty:

        (Xi, Xj) = remove an arc from queue

        if REVISE(Xi, Xj):

            if domain[Xi] is empty:
                return False

            for each neighbour Xk of Xi,
            excluding Xj:

                add (Xk, Xi) to queue

    return True
```

### Time Complexity

$$
O(ed^3)
$$

### Space Complexity

$$
O(e+nd)
$$

Where:

- e = Number of directed arcs.
- d = Maximum domain size.
- n = Number of variables.

### Advantages

- Removes inconsistent domain values.
- Reduces the search space.
- Detects certain constraint violations early.
- Improves the efficiency of backtracking search.

### Limitations

- Arc consistency does not always guarantee a complete solution.
- Additional search may be required to assign values to all variables.

Therefore, AC-3 is combined with backtracking search to solve the Telangana district graph coloring problem.

## 3. Backtracking Search with AC-3

Backtracking is a search technique used to solve Constraint Satisfaction Problems by assigning values to variables and checking whether the constraints are satisfied.

If an assignment violates a constraint or leads to an empty domain, the algorithm returns to the previous assignment and tries another value.

### Minimum Remaining Values (MRV)

The MRV heuristic selects the variable with the fewest remaining possible values in its domain.

This helps identify difficult variables early and reduces unnecessary search.

### Methodology

1. Select an unassigned district using the MRV heuristic.
2. Assign an available color to the selected district.
3. Apply AC-3 to propagate the constraints.
4. Check whether the remaining domains are consistent.
5. Continue assigning colors recursively.
6. Backtrack if a constraint violation occurs.
7. Return the solution when all districts have valid color assignments.

Combining backtracking with AC-3 improves search efficiency by eliminating inconsistent values during the search process.

## Visualization and Observation

The Telangana district coloring solution was visualized using geographical boundary data and NetworkX graph representation.

Each district was assigned a color using backtracking search combined with the AC-3 algorithm and the Minimum Remaining Values heuristic.

The geographical map displays the assigned colors, while the adjacency graph represents the constraint relationships between neighbouring districts.

The color distribution graph shows the number of districts assigned to each available color.

The visualization demonstrates the practical application of Constraint Satisfaction Problems in geographical map coloring.

## Results and Observations

- All 33 districts of Telangana were represented as variables in a Constraint Satisfaction Problem.
- Geographical boundary data was used to construct an undirected district adjacency graph.
- Four colors were considered as the initial domain of each district.
- The AC-3 algorithm was implemented to enforce arc consistency and eliminate inconsistent domain values.
- Backtracking search combined with the Minimum Remaining Values heuristic was used to obtain a coloring solution.
- The assigned colors were visualized using a geographical map and an adjacency graph.
- Test cases were implemented to evaluate constraint satisfaction, conflict detection and solution correctness.

## Limitations

- The accuracy of district adjacency relationships depends on the geographical boundary dataset.
- The dataset contains historical district names, which were standardized during preprocessing.
- Small gaps or inconsistencies in geographical boundaries may affect adjacency detection.
- AC-3 alone cannot guarantee a complete solution for every CSP.
- Backtracking may require significant computational resources for larger and more complex problems.
- The implementation finds a valid coloring solution but does not explicitly minimize the number of colors used.

## Future Scope

- Integration of updated official geographical boundary datasets.
- Implementation of additional heuristics such as Least Constraining Value and Degree Heuristic.
- Comparison of AC-3 with other constraint propagation algorithms.
- Extension to graph coloring problems involving other Indian states.
- Application of CSP techniques to examination scheduling, resource allocation and timetable generation.

## Conclusion

This assignment demonstrates the application of Constraint Satisfaction Problems in geographical map coloring.

The AC-3 algorithm was implemented to enforce arc consistency, while backtracking search and the Minimum Remaining Values heuristic were used to assign colors to the 33 districts of Telangana.

The generated solution was evaluated by checking the adjacency constraints and identifying possible color conflicts. Geographical visualization and graph representation were used to demonstrate the practical application of the implemented algorithms.

The assignment provides an understanding of constraint propagation, heuristic search, graph coloring and their applications in Artificial Intelligence.

## References

1. Stuart Russell and Peter Norvig, Artificial Intelligence: A Modern Approach, 4th Edition, Pearson.
2. India Maps Data Repository – https://github.com/udit-001/india-maps-data
3. NetworkX Documentation – https://networkx.org/documentation/stable/
4. GeoPandas Documentation – https://geopandas.org/
5. Matplotlib Documentation – https://matplotlib.org/stable/