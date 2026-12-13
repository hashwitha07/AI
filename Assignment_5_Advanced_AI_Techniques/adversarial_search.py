# Notebook cell 2
import math
import random
import time
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

random.seed(42)

print("Libraries imported successfully!")

# Notebook cell 3
# Create an empty board
def create_board():
    return [" "] * 9


# Display the board
def display_board(board):
    for i in range(0, 9, 3):
        print(" | ".join(board[i:i+3]))
        if i < 6:
            print("---------")


# Winning combinations
winning_combinations = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6)
]


# Check winner
def check_winner(board, player):
    return any(
        all(board[i] == player for i in combination)
        for combination in winning_combinations
    )


# Find available moves
def available_moves(board):
    return [i for i in range(9) if board[i] == " "]


# Check terminal state
def is_terminal(board):
    return (
        check_winner(board, "X")
        or check_winner(board, "O")
        or not available_moves(board)
    )


# Utility function
def utility(board):
    if check_winner(board, "X"):
        return 1
    if check_winner(board, "O"):
        return -1
    return 0


print("Game functions implemented successfully!")

# Notebook cell 4
# Minimax Algorithm

def minimax(board, maximizing, stats):

    stats["nodes"] += 1

    if is_terminal(board):
        return utility(board)

    if maximizing:

        best_score = -math.inf

        for move in available_moves(board):

            board[move] = "X"

            score = minimax(board, False, stats)

            board[move] = " "

            best_score = max(best_score, score)

        return best_score

    else:

        best_score = math.inf

        for move in available_moves(board):

            board[move] = "O"

            score = minimax(board, True, stats)

            board[move] = " "

            best_score = min(best_score, score)

        return best_score


# Find the best move for X

def minimax_best_move(board):

    best_score = -math.inf
    best_move = None
    stats = {"nodes": 0}

    if is_terminal(board):
        return None, utility(board), 0

    for move in available_moves(board):

        board[move] = "X"

        score = minimax(board, False, stats)

        board[move] = " "

        if score > best_score:
            best_score = score
            best_move = move

    return best_move, best_score, stats["nodes"]


print("Minimax algorithm implemented successfully!")

# Notebook cell 5
# Test board

test_board = [
    "X", "O", "X",
    "O", "X", " ",
    " ", "O", " "
]

print("Initial Board:")
display_board(test_board)

start = time.perf_counter()

move, score, nodes = minimax_best_move(test_board)

elapsed = time.perf_counter() - start

print("\nBest Move:", move)
print("Minimax Score:", score)
print("Nodes Explored:", nodes)
print("Execution Time:", round(elapsed, 6), "seconds")

result_board = test_board.copy()
result_board[move] = "X"

print("\nBoard After AI Move:")
display_board(result_board)

print("\nAI Wins:", check_winner(result_board, "X"))

# Notebook cell 7
# Alpha-Beta Pruning Algorithm

def alpha_beta(board, alpha, beta, maximizing, stats):

    stats["nodes"] += 1

    if is_terminal(board):
        return utility(board)

    if maximizing:

        best_score = -math.inf

        for move in available_moves(board):

            board[move] = "X"

            score = alpha_beta(
                board, alpha, beta, False, stats
            )

            board[move] = " "

            best_score = max(best_score, score)
            alpha = max(alpha, best_score)

            if alpha >= beta:
                stats["cutoffs"] += 1
                break

        return best_score

    else:

        best_score = math.inf

        for move in available_moves(board):

            board[move] = "O"

            score = alpha_beta(
                board, alpha, beta, True, stats
            )

            board[move] = " "

            best_score = min(best_score, score)
            beta = min(beta, best_score)

            if alpha >= beta:
                stats["cutoffs"] += 1
                break

        return best_score


# Find best move for X

def alpha_beta_best_move(board):

    best_score = -math.inf
    best_move = None

    alpha = -math.inf
    beta = math.inf

    stats = {"nodes": 0, "cutoffs": 0}

    if is_terminal(board):
        return None, utility(board), 0, 0

    for move in available_moves(board):

        board[move] = "X"

        score = alpha_beta(
            board, alpha, beta, False, stats
        )

        board[move] = " "

        if score > best_score:
            best_score = score
            best_move = move

        alpha = max(alpha, best_score)

    return (
        best_move,
        best_score,
        stats["nodes"],
        stats["cutoffs"]
    )


print("Alpha-Beta Pruning implemented successfully!")

# Notebook cell 8
# Test Alpha-Beta Pruning

test_board = [
    "X", "O", "X",
    "O", "X", " ",
    " ", "O", " "
]

print("Initial Board:")
display_board(test_board)

start = time.perf_counter()

ab_move, ab_score, ab_nodes, ab_cutoffs = (
    alpha_beta_best_move(test_board)
)

ab_time = time.perf_counter() - start

print("\nBest Move:", ab_move)
print("Alpha-Beta Score:", ab_score)
print("Nodes Explored:", ab_nodes)
print("Pruning Cutoffs:", ab_cutoffs)
print("Execution Time:", round(ab_time, 6), "seconds")

ab_board = test_board.copy()
ab_board[ab_move] = "X"

print("\nBoard After AI Move:")
display_board(ab_board)

print("\nAI Wins:", check_winner(ab_board, "X"))

# Notebook cell 9
# Compare both algorithms on an empty board

comparison_board = create_board()

# Minimax
start = time.perf_counter()

mm_move, mm_score, mm_nodes = (
    minimax_best_move(comparison_board)
)

mm_time = time.perf_counter() - start

# Alpha-Beta Pruning
start = time.perf_counter()

ab_move, ab_score, ab_nodes, ab_cutoffs = (
    alpha_beta_best_move(comparison_board)
)

ab_time = time.perf_counter() - start

# Comparison table
comparison_df = pd.DataFrame({
    "Algorithm": ["Minimax", "Alpha-Beta Pruning"],
    "Best Move": [mm_move, ab_move],
    "Utility Score": [mm_score, ab_score],
    "Nodes Explored": [mm_nodes, ab_nodes],
    "Execution Time": [mm_time, ab_time]
})

display(comparison_df)

reduction = (1 - ab_nodes / mm_nodes) * 100

print("Node Reduction:", round(reduction, 2), "%")
print("Same Optimal Score:", mm_score == ab_score)

# Notebook cell 10
# Visualize nodes explored

plt.figure(figsize=(8, 5))

bars = plt.bar(
    comparison_df["Algorithm"],
    comparison_df["Nodes Explored"],
    color=["steelblue", "seagreen"]
)

plt.bar_label(bars)

plt.title("Minimax vs Alpha-Beta Pruning")
plt.xlabel("Algorithm")
plt.ylabel("Number of Nodes Explored")
plt.tight_layout()
plt.show()

# Notebook cell 13
# Heuristic Evaluation Function

def heuristic_evaluation(board):

    if is_terminal(board):
        return utility(board) * 100

    score = 0

    for combination in winning_combinations:

        line = [board[i] for i in combination]

        x_count = line.count("X")
        o_count = line.count("O")
        empty_count = line.count(" ")

        if x_count == 2 and empty_count == 1:
            score += 10

        elif x_count == 1 and empty_count == 2:
            score += 1

        elif o_count == 2 and empty_count == 1:
            score -= 10

        elif o_count == 1 and empty_count == 2:
            score -= 1

    return score


print("Heuristic evaluation function implemented!")

# Notebook cell 14
# Heuristic Alpha-Beta Pruning

def heuristic_alpha_beta(
    board, depth, alpha, beta, maximizing, stats
):

    stats["nodes"] += 1

    # Terminal state or depth limit
    if is_terminal(board) or depth == 0:
        return heuristic_evaluation(board)

    if maximizing:

        best_score = -math.inf

        for move in available_moves(board):

            board[move] = "X"

            score = heuristic_alpha_beta(
                board, depth - 1,
                alpha, beta, False, stats
            )

            board[move] = " "

            best_score = max(best_score, score)
            alpha = max(alpha, best_score)

            if alpha >= beta:
                stats["cutoffs"] += 1
                break

        return best_score

    else:

        best_score = math.inf

        for move in available_moves(board):

            board[move] = "O"

            score = heuristic_alpha_beta(
                board, depth - 1,
                alpha, beta, True, stats
            )

            board[move] = " "

            best_score = min(best_score, score)
            beta = min(beta, best_score)

            if alpha >= beta:
                stats["cutoffs"] += 1
                break

        return best_score


# Find the best move for X

def heuristic_best_move(board, depth=3):

    best_score = -math.inf
    best_move = None

    alpha = -math.inf
    beta = math.inf

    stats = {"nodes": 0, "cutoffs": 0}

    if depth < 1:
        raise ValueError("Depth must be at least 1")

    if is_terminal(board):
        return None, heuristic_evaluation(board), 0, 0

    for move in available_moves(board):

        board[move] = "X"

        score = heuristic_alpha_beta(
            board, depth - 1,
            alpha, beta, False, stats
        )

        board[move] = " "

        if score > best_score:
            best_score = score
            best_move = move

        alpha = max(alpha, best_score)

    return (
        best_move,
        best_score,
        stats["nodes"],
        stats["cutoffs"]
    )


print("Heuristic Alpha-Beta implemented successfully!")

# Notebook cell 15
# Test Heuristic Alpha-Beta Pruning

test_board = [
    "X", "O", "X",
    "O", "X", " ",
    " ", "O", " "
]

print("Initial Board:")
display_board(test_board)

start = time.perf_counter()

h_move, h_score, h_nodes, h_cutoffs = (
    heuristic_best_move(test_board, depth=3)
)

h_time = time.perf_counter() - start

print("\nBest Move:", h_move)
print("Heuristic Score:", h_score)
print("Nodes Explored:", h_nodes)
print("Pruning Cutoffs:", h_cutoffs)
print("Execution Time:", round(h_time, 6), "seconds")

h_board = test_board.copy()
h_board[h_move] = "X"

print("\nBoard After AI Move:")
display_board(h_board)

print("\nAI Wins:", check_winner(h_board, "X"))

# Notebook cell 16
# Compare different search depths

depth_results = []

for depth in [1, 2, 3, 4, 5]:

    board = create_board()

    start = time.perf_counter()

    move, score, nodes, cutoffs = (
        heuristic_best_move(board, depth)
    )

    elapsed = time.perf_counter() - start

    depth_results.append({
        "Search Depth": depth,
        "Best Move": move,
        "Heuristic Score": score,
        "Nodes Explored": nodes,
        "Pruning Cutoffs": cutoffs,
        "Execution Time": elapsed
    })

depth_df = pd.DataFrame(depth_results)

display(depth_df)

# Visualize search depth vs nodes explored

plt.figure(figsize=(8, 5))

plt.plot(
    depth_df["Search Depth"],
    depth_df["Nodes Explored"],
    marker="o",
    color="purple"
)

plt.title("Effect of Search Depth on Node Exploration")
plt.xlabel("Search Depth")
plt.ylabel("Nodes Explored")
plt.xticks([1, 2, 3, 4, 5])
plt.grid(alpha=0.3)
plt.show()

# Notebook cell 19
# Monte Carlo Tree Search Node

class MCTSNode:

    def __init__(self, board, player,
                 parent=None, move=None):

        self.board = board.copy()
        self.player = player
        self.parent = parent
        self.move = move

        self.children = []
        self.visits = 0
        self.reward = 0

        self.untried_moves = (
            available_moves(board)
            if not is_terminal(board)
            else []
        )

    def best_child(self, c=math.sqrt(2)):

        def uct(child):

            if child.visits == 0:
                return math.inf

            average = child.reward / child.visits

            # Account for the current player's objective
            exploitation = (
                average if self.player == "X"
                else -average
            )

            exploration = c * math.sqrt(
                math.log(self.visits) / child.visits
            )

            return exploitation + exploration

        return max(self.children, key=uct)


print("MCTS node class implemented successfully!")

# Notebook cell 20
# Monte Carlo Tree Search Algorithm

def mcts_best_move(board, iterations=1000):

    if iterations < 1:
        raise ValueError("Iterations must be positive")

    if is_terminal(board):
        return None, 0, 0

    root = MCTSNode(board, "X")
    nodes_created = 1

    for _ in range(iterations):

        node = root

        # Phase 1: Selection
        while (
            not is_terminal(node.board)
            and not node.untried_moves
            and node.children
        ):
            node = node.best_child()

        # Phase 2: Expansion
        if node.untried_moves:

            move = random.choice(node.untried_moves)
            node.untried_moves.remove(move)

            new_board = node.board.copy()
            new_board[move] = node.player

            next_player = (
                "O" if node.player == "X" else "X"
            )

            child = MCTSNode(
                new_board, next_player, node, move
            )

            node.children.append(child)
            node = child
            nodes_created += 1

        # Phase 3: Simulation
        simulation_board = node.board.copy()
        player = node.player

        while not is_terminal(simulation_board):

            move = random.choice(
                available_moves(simulation_board)
            )

            simulation_board[move] = player

            player = "O" if player == "X" else "X"

        reward = utility(simulation_board)

        # Phase 4: Backpropagation
        while node is not None:

            node.visits += 1
            node.reward += reward
            node = node.parent

    # Select the most visited child
    best = max(
        root.children,
        key=lambda child: child.visits
    )

    return (
        best.move,
        best.reward / best.visits,
        nodes_created
    )


print("MCTS algorithm implemented successfully!")

# Notebook cell 21
# Test Monte Carlo Tree Search

random.seed(42)

test_board = [
    "X", "O", "X",
    "O", "X", " ",
    " ", "O", " "
]

print("Initial Board:")
display_board(test_board)

start = time.perf_counter()

mcts_move, mcts_score, mcts_nodes = (
    mcts_best_move(test_board, iterations=1000)
)

mcts_time = time.perf_counter() - start

print("\nBest Move:", mcts_move)
print("Estimated Reward:", round(mcts_score, 4))
print("Tree Nodes Created:", mcts_nodes)
print("Total Simulations: 1000")
print("Execution Time:", round(mcts_time, 6), "seconds")

mcts_board = test_board.copy()
mcts_board[mcts_move] = "X"

print("\nBoard After AI Move:")
display_board(mcts_board)

print("\nAI Wins:", check_winner(mcts_board, "X"))

# Notebook cell 22
# Compare different simulation budgets

mcts_results = []

for iterations in [100, 500, 1000, 2000, 5000]:

    random.seed(42)

    board = create_board()

    start = time.perf_counter()

    move, score, nodes = mcts_best_move(
        board, iterations
    )

    elapsed = time.perf_counter() - start

    mcts_results.append({
        "Simulations": iterations,
        "Best Move": move,
        "Estimated Reward": score,
        "Tree Nodes Created": nodes,
        "Execution Time": elapsed
    })

mcts_df = pd.DataFrame(mcts_results)

display(mcts_df)

# Visualize simulation budget vs execution time

plt.figure(figsize=(8, 5))

plt.plot(
    mcts_df["Simulations"],
    mcts_df["Execution Time"],
    marker="o",
    color="darkorange"
)

plt.title("Effect of MCTS Simulation Budget")
plt.xlabel("Number of Simulations")
plt.ylabel("Execution Time (seconds)")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

# Notebook cell 24
# Performance comparison of all four algorithms

results = []

algorithms = {
    "Minimax": minimax_best_move,
    "Alpha-Beta Pruning": alpha_beta_best_move,
    "Heuristic Alpha-Beta": lambda b: heuristic_best_move(b, 3),
    "MCTS": lambda b: mcts_best_move(b, 1000)
}

for name, algorithm in algorithms.items():

    board = create_board()
    random.seed(42)

    start = time.perf_counter()

    result = algorithm(board)

    elapsed = time.perf_counter() - start

    results.append({
        "Algorithm": name,
        "Best Move": result[0],
        "Evaluation Score": result[1],
        "Node Count": result[2],
        "Execution Time (seconds)": elapsed
    })

final_comparison_df = pd.DataFrame(results)

display(final_comparison_df)

# Notebook cell 25
# Node count comparison

plt.figure(figsize=(10, 5))

bars = plt.bar(
    final_comparison_df["Algorithm"],
    final_comparison_df["Node Count"],
    color=["steelblue", "seagreen", "purple", "orange"]
)

plt.bar_label(bars)
plt.yscale("log")
plt.title("Adversarial Search Algorithms - Node Count")
plt.ylabel("Node Count (Log Scale)")
plt.xticks(rotation=15)
plt.tight_layout()
plt.show()


# Execution time comparison

plt.figure(figsize=(10, 5))

bars = plt.bar(
    final_comparison_df["Algorithm"],
    final_comparison_df["Execution Time (seconds)"],
    color=["steelblue", "seagreen", "purple", "orange"]
)

plt.bar_label(bars, fmt="%.4f")
plt.title("Adversarial Search Algorithms - Execution Time")
plt.ylabel("Execution Time (seconds)")
plt.xticks(rotation=15)
plt.tight_layout()
plt.show()

# Notebook cell 26
# Define test cases

test_cases = {
    "Immediate Win": [
        "X", "O", "X",
        "O", "X", " ",
        " ", "O", " "
    ],

    "Block Opponent": [
        "O", "O", " ",
        " ", "X", " ",
        "X", " ", " "
    ],

    "Empty Board": create_board(),

    "Completed Draw": [
        "X", "O", "X",
        "X", "O", "O",
        "O", "X", "X"
    ]
}

test_results = []

for test_name, board in test_cases.items():

    for name, algorithm in algorithms.items():

        random.seed(42)

        move = algorithm(board.copy())[0]

        if test_name == "Immediate Win":

            passed = move in [6, 8]

        elif test_name == "Block Opponent":

            passed = move == 2

        elif test_name == "Empty Board":

            passed = move in available_moves(board)

        else:

            passed = move is None

        test_results.append({
            "Test Case": test_name,
            "Algorithm": name,
            "Selected Move": move,
            "Result": "PASS" if passed else "FAIL"
        })

final_test_df = pd.DataFrame(test_results)

display(final_test_df)

print("Total Tests:", len(final_test_df))
print("Passed:", (final_test_df["Result"] == "PASS").sum())
print("Failed:", (final_test_df["Result"] == "FAIL").sum())
