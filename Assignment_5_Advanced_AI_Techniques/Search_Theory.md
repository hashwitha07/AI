# Advanced Artificial Intelligence Techniques

## Aim

To study and implement advanced Artificial Intelligence techniques involving adversarial search, intelligent travel planning, knowledge representation and probabilistic reasoning.

## Objectives

- To study and implement the Minimax algorithm.
- To implement Alpha-Beta Pruning and improve search efficiency.
- To implement Heuristic Alpha-Beta Pruning using an evaluation function.
- To implement Monte Carlo Tree Search with suitable test cases.
- To compare the performance of adversarial search algorithms.
- To develop an AI-based travel planner using existing knowledge bases.
- To incorporate tourist destinations, food preferences, wine ontology, personalized recommendations and estimated travel costs.
- To study knowledge graphs and their development tools.
- To explore Bayesian Network modeling and inference tools.
- To implement a Bayesian Network using a practical example.

## Introduction

Artificial Intelligence involves developing intelligent systems capable of reasoning, learning, planning and decision-making.

Adversarial search algorithms such as Minimax, Alpha-Beta Pruning and Monte Carlo Tree Search are used to make intelligent decisions in competitive environments.

Knowledge bases, ontologies and knowledge graphs provide structured representations of information that support intelligent reasoning and personalized recommendations.

Bayesian Networks enable probabilistic reasoning and decision-making under uncertainty.

This assignment focuses on the theoretical understanding and practical implementation of these advanced Artificial Intelligence techniques using Python.

## Part A – Minimax Algorithm

### Definition

Minimax is an adversarial search algorithm used in two-player, zero-sum games. It determines the optimal move by assuming that both players play optimally.

The MAX player attempts to maximize the utility value, while the MIN player attempts to minimize the utility value.

### Working Principle

1. Generate all possible moves from the current game state.
2. Construct the game tree recursively.
3. Evaluate terminal states using a utility function.
4. Select the maximum value at MAX nodes.
5. Select the minimum value at MIN nodes.
6. Return the optimal move.

### Utility Function

For Tic-Tac-Toe:

- X wins: +1
- O wins: −1
- Draw: 0

### Complexity

- Time Complexity: O(b^m)
- Space Complexity: O(bm) for conventional depth-first search.

Where b is the branching factor and m is the maximum depth of the game tree.

### Applications

- Chess
- Tic-Tac-Toe
- Checkers
- Competitive decision-making
- Intelligent game-playing agents

## Part B – Alpha-Beta Pruning

### Definition

Alpha-Beta Pruning is an optimization technique for the Minimax algorithm that reduces the number of nodes explored without affecting the optimal decision.

It eliminates branches of the game tree that cannot influence the final result.

### Important Parameters

- Alpha (α): The best value that the maximizing player can guarantee so far.
- Beta (β): The best value that the minimizing player can guarantee so far.

### Pruning Condition

Pruning occurs when α ≥ β.

### Working Principle

1. Initialize alpha to negative infinity and beta to positive infinity.
2. Explore the game tree recursively.
3. Update alpha at maximizing nodes.
4. Update beta at minimizing nodes.
5. Stop exploring a branch when alpha becomes greater than or equal to beta.
6. Return the optimal move.

### Complexity

- Best-case time complexity: O(b^(m/2))
- Worst-case time complexity: O(b^m)
- Space complexity: O(bm) for conventional depth-first search.

### Advantages

- Reduces unnecessary node exploration.
- Improves computational efficiency.
- Produces the same optimal utility as Minimax.
- Enables deeper exploration of game trees.

### Applications

- Chess
- Tic-Tac-Toe
- Checkers
- Adversarial decision-making

### Results and Observations

Minimax and Alpha-Beta Pruning were implemented using the Tic-Tac-Toe game.

Alpha-Beta Pruning eliminates unnecessary branches of the game tree using alpha and beta values.

The algorithms were compared based on their selected moves, utility scores, number of explored nodes and execution times.

Alpha-Beta Pruning preserves the optimal utility of Minimax while reducing the number of explored nodes. Its efficiency depends on the order in which game states are explored.

The comparison demonstrates the importance of pruning techniques in improving adversarial search efficiency.

## Part C – Heuristic Alpha-Beta Pruning

### Definition

Heuristic Alpha-Beta Pruning is an extension of the Alpha-Beta Pruning algorithm that uses a depth limit and a heuristic evaluation function to estimate the utility of non-terminal game states.

Instead of exploring the entire game tree, the algorithm searches up to a predefined depth and evaluates the remaining states using heuristic information.

### Evaluation Function

The heuristic evaluation function estimates the strength of a game state based on potential winning combinations.

For Tic-Tac-Toe:

- Two X symbols and one empty position: +10
- One X symbol and two empty positions: +1
- Two O symbols and one empty position: −10
- One O symbol and two empty positions: −1
- X wins: +100
- O wins: −100
- Draw: 0

### Working Principle

1. Initialize alpha and beta values.
2. Define the maximum search depth.
3. Explore possible moves recursively.
4. Evaluate terminal states using the utility function.
5. Evaluate non-terminal states using the heuristic function when the depth limit is reached.
6. Update alpha and beta values.
7. Prune unnecessary branches.
8. Select the move with the best estimated score.

### Complexity

- Best-case time complexity: O(b^(d/2))
- Worst-case time complexity: O(b^d)
- Space complexity: O(bd)

Where b represents the branching factor and d represents the predefined search depth.

### Advantages

- Reduces computational complexity.
- Supports decision-making in large search spaces.
- Avoids exhaustive exploration.
- Provides faster approximate decisions.

### Limitations

- Performance depends on the quality of the heuristic function.
- A limited search depth may result in suboptimal decisions.
- Important future moves may be missed due to the horizon effect.

### Results and Observations

Heuristic Alpha-Beta Pruning was implemented using a depth-limited search and a heuristic evaluation function.

The evaluation function estimates the strength of game states by considering potential winning combinations for both players.

Different search depths were analyzed based on the selected move, heuristic score, number of explored nodes, pruning cutoffs and execution time.

Increasing the search depth generally increases computational requirements but allows the algorithm to consider more future game states.

The implementation demonstrates the trade-off between computational efficiency and decision quality in adversarial search problems.

## Part D – Monte Carlo Tree Search (MCTS)

### Definition

Monte Carlo Tree Search is a probabilistic search algorithm used for decision-making in large and complex search spaces. It uses repeated simulations to estimate the quality of possible actions.

### Four Phases of MCTS

1. **Selection:** Select a promising child node using the Upper Confidence Bound for Trees (UCT) formula.

2. **Expansion:** Expand the selected node by adding a new child representing an unexplored action.

3. **Simulation:** Perform a random simulation from the newly expanded node until a terminal state is reached.

4. **Backpropagation:** Update the visit counts and reward values of the nodes along the selected path.

### UCT Formula

The Upper Confidence Bound for Trees balances exploration and exploitation.

UCT = Average Reward + C × √(ln(N) / n)

Where:

- N = Number of visits to the parent node.
- n = Number of visits to the child node.
- C = Exploration constant.
- Average Reward = Estimated quality of the child node.

### Complexity

The computational complexity depends on the number of simulations, search depth and simulation cost.

For I iterations and maximum game depth d, a simplified time complexity is O(I × d), assuming bounded branching and constant-cost game operations.

### Advantages

- Does not require exhaustive game tree exploration.
- Balances exploration and exploitation.
- Suitable for large and complex search spaces.
- Can improve decision quality with additional simulations.

### Limitations

- Does not guarantee an optimal move with a limited number of simulations.
- Performance depends on the simulation budget.
- Random simulations may produce inaccurate estimates.

### Applications

- AlphaGo
- Chess and board games
- Robotics
- Automated planning
- Intelligent decision-making systems

### Results and Observations

Monte Carlo Tree Search was implemented using the four phases of selection, expansion, simulation and backpropagation.

The UCT formula was used to balance exploration and exploitation during node selection.

The algorithm was evaluated using different simulation budgets of 100, 500, 1000, 2000 and 5000 iterations.

The selected moves, estimated rewards, tree nodes created and execution times were recorded.

Unlike Minimax, MCTS estimates the quality of game states through repeated simulations rather than exhaustive search.

Increasing the number of simulations generally improves the reliability of reward estimates but increases computational requirements.

The implementation demonstrates the application of probabilistic search techniques in intelligent game-playing systems.

## Comparative Analysis of Adversarial Search Algorithms

| Parameter | Minimax | Alpha-Beta Pruning | Heuristic Alpha-Beta | MCTS |
|---|---|---|---|---|
| Search Method | Exhaustive | Pruned search | Depth-limited search | Simulation-based |
| Optimality | Guaranteed | Guaranteed | Not always guaranteed | Not guaranteed with finite simulations |
| Heuristic Required | No | No | Yes | Not required for basic MCTS |
| Time Complexity | O(b^m) | O(b^(m/2)) best case | O(b^d) worst case | O(I × d) under simplified assumptions |
| Decision Type | Deterministic | Deterministic | Heuristic-based | Probabilistic |
| Main Advantage | Optimal decision | Reduced node exploration | Limited computational cost | Flexible simulation budget |
| Main Limitation | Large search space | Depends on move ordering | Horizon effect | Simulation uncertainty |

### Results and Observations

All four adversarial search algorithms were implemented using a common Tic-Tac-Toe environment.

The algorithms were evaluated using selected moves, evaluation scores, node counts, execution times and test cases.

Minimax provides optimal decisions through exhaustive search. Alpha-Beta Pruning preserves optimal decisions while eliminating unnecessary branches.

Heuristic Alpha-Beta Pruning reduces computational requirements by limiting the search depth and estimating game-state values.

Monte Carlo Tree Search uses repeated simulations to estimate the quality of possible actions.

The comparison demonstrates the trade-off between optimality, computational efficiency and decision quality.

The evaluation scores of the algorithms use different scales and cannot be directly compared. Similarly, MCTS counts created tree nodes, whereas the other algorithms count visited search nodes. Therefore, node counts must be interpreted with this distinction in mind.

## Part F – AI Travel Planner Using Existing Knowledge Bases

### Aim

To develop an intelligent travel planning system that generates personalized travel recommendations using existing knowledge bases, ontologies and user preferences.

### Knowledge Base

A knowledge base is a structured collection of facts, concepts, relationships and rules that supports intelligent reasoning and decision-making.

### Ontology

An ontology formally represents concepts, properties and relationships within a particular domain.

The Wine Ontology represents knowledge related to wine categories, characteristics, geographical regions and other domain concepts.

### Proposed System

The proposed AI travel planner combines external knowledge sources with a locally maintained knowledge base to recommend suitable travel destinations.

### Input Parameters

- Travel budget
- Number of travel days
- Preferred activities
- Food preferences
- Interest in wine-related experiences

### System Methodology

1. Retrieve information from existing knowledge bases.
2. Organize destination, food and activity information.
3. Collect user preferences.
4. Filter destinations based on budget.
5. Rank destinations using preference-matching rules.
6. Generate personalized travel itineraries.
7. Estimate the total travel expenditure.

### Applications

- Intelligent tourism recommendation systems
- Personalized itinerary generation
- Budget-based travel planning
- Food and activity recommendations
- Knowledge-based decision-support systems

## Part G – Knowledge Graphs and Tools

### Definition

A knowledge graph is a structured representation of real-world entities and the relationships between them.

Knowledge graphs represent information using nodes, edges and properties.

### Components

- Nodes: Represent entities such as cities, tourist attractions, food and activities.
- Edges: Represent relationships between entities.
- Properties: Represent additional information about entities.
- Triples: Represent knowledge in the form of subject, predicate and object.

### Example Triples

- Hyderabad — hasTouristPlace — Charminar
- Hyderabad — hasFood — Biryani
- Goa — offersActivity — Beach
- Nashik — hasTouristPlace — Sula Vineyards

### Knowledge Graph Tools

| Tool | Purpose |
|---|---|
| NetworkX | Graph construction, analysis and visualization |
| Neo4j | Graph database management and Cypher queries |
| RDFLib | RDF graph construction and SPARQL queries |
| Protégé | Ontology creation and editing |
| Apache Jena | Semantic web and RDF data processing |
| Wikidata | Public structured knowledge base |
| GraphDB | RDF storage, reasoning and semantic queries |

### Applications

- Recommendation systems
- Semantic search engines
- Question-answering systems
- Intelligent assistants
- Healthcare knowledge representation
- Travel planning and tourism

### Proposed Implementation

The travel knowledge base is represented as a knowledge graph using NetworkX. RDFLib is used to represent semantic relationships as RDF triples and perform SPARQL queries.

### Results and Observations

The travel knowledge graph was constructed using NetworkX and RDFLib.

Entities such as destinations, tourist attractions, food and activities were represented as nodes, while their relationships were represented as edges.

The RDF knowledge graph represented information using subject-predicate-object triples.

SPARQL queries were implemented to retrieve tourist attractions, identify destinations offering vegetarian food and filter destinations based on daily travel costs.

The knowledge graph was exported in Turtle format for future use with semantic web tools.

This implementation demonstrates the application of structured knowledge representation and semantic querying in intelligent recommendation systems.

## Part H – Bayesian Networks

### Definition

A Bayesian Network is a probabilistic graphical model that represents random variables and their conditional dependencies using a Directed Acyclic Graph (DAG).

Bayesian Networks are used to perform reasoning and decision-making under uncertainty.

### Components

- Nodes: Represent random variables.
- Directed Edges: Represent conditional dependencies between variables.
- Conditional Probability Tables (CPTs): Represent the probability distribution of each variable given its parent variables.
- Evidence: Represents observed information.
- Inference: Determines the probability of unknown variables using available evidence.

### Bayes' Theorem

Bayes' theorem calculates the conditional probability of an event based on prior knowledge and observed evidence.

P(A|B) = P(B|A) × P(A) / P(B)

### Bayesian Network Tools

| Tool | Purpose |
|---|---|
| pgmpy | Python-based probabilistic graphical modeling and inference |
| GeNIe | Graphical Bayesian Network modeling |
| Netica | Probabilistic reasoning and decision analysis |
| Hugin | Bayesian Network modeling and inference |
| pyAgrum | Probabilistic graphical models and inference |
| bnlearn | Bayesian Network learning and analysis |

### Applications

- Medical diagnosis
- Weather prediction
- Risk assessment
- Fault detection
- Fraud detection
- Intelligent decision-support systems

### Proposed Implementation

A weather-based Bayesian Network is implemented using Python and pgmpy to determine the probability of rain based on observed weather conditions.

### Results and Observations

A Bayesian Network was implemented using the pgmpy library with four variables: Cloudy, Rain, Sprinkler and Wet Grass.

Conditional Probability Tables were defined to represent the probabilistic relationships between variables.

The Variable Elimination algorithm was used to perform probabilistic inference under different evidence conditions.

The probability of rain was evaluated with and without evidence. The results demonstrate how observed evidence influences posterior probability distributions.

The network structure and inference results were evaluated using test cases.

### Limitations

- Conditional probabilities were manually defined rather than learned from real-world weather data.
- The network contains a limited number of variables.
- The accuracy of inference depends on the specified network structure and probability distributions.
- Exact inference may become computationally expensive for larger Bayesian Networks.
- The model is intended for educational purposes rather than real-world weather forecasting.

### Applications

Bayesian Networks can be applied to medical diagnosis, weather forecasting, fault detection, risk assessment and intelligent decision-support systems.

## Overall Results

The assignment explored and implemented advanced Artificial Intelligence techniques using Python.

Minimax, Alpha-Beta Pruning, Heuristic Alpha-Beta Pruning and Monte Carlo Tree Search were implemented using the Tic-Tac-Toe game. Their performance was evaluated based on selected moves, node counts, execution times and test cases.

An AI-based travel planner was developed using a local knowledge base, Wikidata integration and the W3C Wine Ontology. The system generates personalized destination recommendations, day-wise itineraries and estimated travel expenses.

Knowledge graphs were constructed using NetworkX and RDFLib. SPARQL queries were implemented to retrieve structured information from the RDF knowledge graph.

A Bayesian Network was implemented using pgmpy to demonstrate probabilistic reasoning and inference under different evidence conditions.

## Overall Limitations

- Exhaustive search algorithms become computationally expensive for larger game environments.
- Heuristic search depends on the quality of the evaluation function.
- Monte Carlo Tree Search does not guarantee optimal decisions with limited simulations.
- Travel recommendations depend on limited destination information and estimated expenses.
- External knowledge base retrieval depends on internet connectivity.
- Bayesian Network probabilities were manually defined for educational purposes.

## Future Scope

- Extend adversarial search algorithms to more complex games.
- Develop advanced heuristic evaluation functions.
- Integrate real-time travel prices, weather and transportation information.
- Expand the knowledge graph using additional external knowledge sources.
- Implement machine learning-based personalized recommendations.
- Learn Bayesian Network parameters from real-world datasets.

## Conclusion

This assignment demonstrates the practical application of advanced Artificial Intelligence techniques in adversarial search, intelligent planning, knowledge representation and probabilistic reasoning.

The implementation of Minimax, Alpha-Beta Pruning, Heuristic Alpha-Beta Pruning and Monte Carlo Tree Search provides an understanding of different decision-making strategies and their computational trade-offs.

The AI travel planner demonstrates how knowledge bases, ontologies and rule-based reasoning can support personalized recommendations.

Knowledge graphs provide structured representations of entities and relationships, while Bayesian Networks enable reasoning under uncertainty.

Overall, the assignment establishes a practical understanding of advanced AI algorithms and their applications in intelligent decision-support systems.

## References

1. Stuart Russell and Peter Norvig, Artificial Intelligence: A Modern Approach, 4th Edition, Pearson.
2. Browne et al., A Survey of Monte Carlo Tree Search Methods, IEEE Transactions on Computational Intelligence and AI in Games, 2012.
3. W3C Wine Ontology – https://www.w3.org/TR/owl-guide/wine.rdf
4. Wikidata – https://www.wikidata.org/
5. NetworkX Documentation – https://networkx.org/documentation/stable/
6. RDFLib Documentation – https://rdflib.readthedocs.io/
7. pgmpy Documentation – https://pgmpy.org/
8. W3C SPARQL Query Language – https://www.w3.org/TR/sparql11-query/
9. Matplotlib Documentation – https://matplotlib.org/stable/