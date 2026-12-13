# Notebook cell 48

from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

print("Bayesian Network libraries imported successfully!")

# Notebook cell 49
# Create Bayesian Network structure

model = DiscreteBayesianNetwork([
    ("Cloudy", "Rain"),
    ("Cloudy", "Sprinkler"),
    ("Rain", "WetGrass"),
    ("Sprinkler", "WetGrass")
])

print("Bayesian Network created successfully!")
print("Nodes:", list(model.nodes()))
print("Edges:", list(model.edges()))

# Notebook cell 50
# Bayesian Network Visualization

import networkx as nx

bn_graph = nx.DiGraph()
bn_graph.add_edges_from(model.edges())

positions = {
    "Cloudy": (0, 2),
    "Rain": (-1, 1),
    "Sprinkler": (1, 1),
    "WetGrass": (0, 0)
}

plt.figure(figsize=(8, 6))

nx.draw(
    bn_graph,
    positions,
    with_labels=True,
    node_color="skyblue",
    node_size=4000,
    font_size=12,
    font_weight="bold",
    arrows=True,
    arrowsize=25,
    edge_color="gray",
    width=2
)

plt.title("Weather-Based Bayesian Network")
plt.axis("off")
plt.show()

# Notebook cell 51
# Bayesian Network Inference - Corrected Code

from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

# Create Bayesian Network

model = DiscreteBayesianNetwork([
    ("Cloudy", "Rain"),
    ("Cloudy", "Sprinkler"),
    ("Rain", "WetGrass"),
    ("Sprinkler", "WetGrass")
])

# Define Conditional Probability Tables

cpd_cloudy = TabularCPD(
    "Cloudy", 2,
    [[0.5], [0.5]]
)

cpd_rain = TabularCPD(
    "Rain", 2,
    [[0.8, 0.2],
     [0.2, 0.8]],
    evidence=["Cloudy"],
    evidence_card=[2]
)

cpd_sprinkler = TabularCPD(
    "Sprinkler", 2,
    [[0.5, 0.9],
     [0.5, 0.1]],
    evidence=["Cloudy"],
    evidence_card=[2]
)

cpd_wetgrass = TabularCPD(
    "WetGrass", 2,
    [[1.0, 0.1, 0.1, 0.01],
     [0.0, 0.9, 0.9, 0.99]],
    evidence=["Rain", "Sprinkler"],
    evidence_card=[2, 2]
)

# Add CPDs to the model

model.add_cpds(
    cpd_cloudy,
    cpd_rain,
    cpd_sprinkler,
    cpd_wetgrass
)

# Validate model

print("Model Validation:", model.check_model())

# Perform inference

inference = VariableElimination(model)

query1 = inference.query(
    variables=["Rain"]
)

print("\nProbability of Rain:")
print(query1)

query2 = inference.query(
    variables=["Rain"],
    evidence={"Cloudy": 1}
)

print("\nProbability of Rain Given Cloudy Weather:")
print(query2)

query3 = inference.query(
    variables=["Rain"],
    evidence={"WetGrass": 1}
)

print("\nProbability of Rain Given Wet Grass:")
print(query3)

query4 = inference.query(
    variables=["Rain"],
    evidence={"WetGrass": 1, "Sprinkler": 0}
)

print("\nProbability of Rain Given Wet Grass and Sprinkler OFF:")
print(query4)

# Notebook cell 52
# Compare probability of rain under different evidence

probability_df = pd.DataFrame({
    "Evidence": [
        "No Evidence",
        "Cloudy",
        "Wet Grass",
        "Wet Grass + Sprinkler OFF"
    ],
    "Probability of Rain": [
        query1.values[1],
        query2.values[1],
        query3.values[1],
        query4.values[1]
    ]
})

display(probability_df)

plt.figure(figsize=(10, 5))

bars = plt.bar(
    probability_df["Evidence"],
    probability_df["Probability of Rain"] * 100,
    color=["steelblue", "gray", "seagreen", "orange"]
)

plt.bar_label(bars, fmt="%.2f%%")

plt.title("Bayesian Inference - Probability of Rain")
plt.ylabel("Probability (%)")
plt.ylim(0, 115)
plt.xticks(rotation=15)
plt.tight_layout()
plt.show()

# Notebook cell 53
# Bayesian Network Test Cases

bayesian_tests = {
    "Model structure is valid":
        model.check_model(),

    "Network is acyclic":
        nx.is_directed_acyclic_graph(bn_graph),

    "Four variables available":
        len(model.nodes()) == 4,

    "Prior probability of rain is 0.5":
        np.isclose(query1.values[1], 0.5),

    "Rain probability given cloudy is 0.8":
        np.isclose(query2.values[1], 0.8),

    "Wet grass increases rain probability":
        query3.values[1] > query1.values[1],

    "Rain certain given wet grass and sprinkler OFF":
        np.isclose(query4.values[1], 1.0),

    "Probability distributions are normalized":
        all(
            np.isclose(q.values.sum(), 1)
            for q in [query1, query2, query3, query4]
        )
}

bayesian_test_df = pd.DataFrame({
    "Test Case": list(bayesian_tests.keys()),
    "Result": [
        "PASS" if result else "FAIL"
        for result in bayesian_tests.values()
    ]
})

display(bayesian_test_df)

print("Total Tests:", len(bayesian_tests))
print("Passed:", sum(bayesian_tests.values()))
print("Failed:", len(bayesian_tests) - sum(bayesian_tests.values()))
