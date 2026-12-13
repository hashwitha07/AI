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


# Create an undirected weighted graph

G = nx.Graph()

# Indian cities and sample distances in kilometres

edges = [
    ("Hyderabad", "Bangalore", 570),
    ("Hyderabad", "Mumbai", 710),
    ("Hyderabad", "Vijayawada", 275),
    ("Hyderabad", "Nagpur", 500),
    ("Bangalore", "Chennai", 350),
    ("Bangalore", "Mumbai", 980),
    ("Chennai", "Vijayawada", 450),
    ("Mumbai", "Pune", 150),
    ("Pune", "Hyderabad", 560),
    ("Mumbai", "Ahmedabad", 530),
    ("Ahmedabad", "Delhi", 950),
    ("Nagpur", "Delhi", 1050),
    ("Nagpur", "Kolkata", 1120),
    ("Vijayawada", "Visakhapatnam", 350),
    ("Visakhapatnam", "Kolkata", 880),
    ("Delhi", "Kolkata", 1500)
]

G.add_weighted_edges_from(edges)

print("Graph created successfully!")
print("Number of cities:", G.number_of_nodes())
print("Number of connections:", G.number_of_edges())

plt.figure(figsize=(13, 9))

pos = {
    "Delhi": (77.10, 28.70),
    "Ahmedabad": (72.57, 23.02),
    "Mumbai": (72.87, 19.07),
    "Pune": (73.85, 18.52),
    "Hyderabad": (78.48, 17.38),
    "Bangalore": (77.59, 12.97),
    "Chennai": (80.27, 13.08),
    "Vijayawada": (80.64, 16.50),
    "Visakhapatnam": (83.21, 17.68),
    "Nagpur": (79.08, 21.14),
    "Kolkata": (88.36, 22.57)
}

nx.draw(
    G, pos,
    with_labels=True,
    node_color="skyblue",
    node_size=2200,
    font_size=9,
    font_weight="bold",
    edge_color="gray",
    width=2
)

edge_labels = nx.get_edge_attributes(G, "weight")

nx.draw_networkx_edge_labels(
    G, pos,
    edge_labels=edge_labels,
    font_size=9
)

plt.title("Weighted Graph of Indian Cities")
plt.axis("off")
plt.savefig(OUT / "dijkstra_9.png", bbox_inches="tight")
plt.close()

# Implementation of Dijkstra's algorithm

def dijkstra(graph, source):

    distances = {city: float("inf") for city in graph.nodes}
    previous = {city: None for city in graph.nodes}

    distances[source] = 0
    priority_queue = [(0, source)]

    while priority_queue:

        current_distance, current_city = heapq.heappop(
            priority_queue
        )

        if current_distance > distances[current_city]:
            continue

        for neighbour in graph.neighbors(current_city):

            weight = graph[current_city][neighbour]["weight"]
            new_distance = current_distance + weight

            if new_distance < distances[neighbour]:

                distances[neighbour] = new_distance
                previous[neighbour] = current_city

                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbour)
                )

    return distances, previous


print("Dijkstra's algorithm implemented successfully!")

# Function to reconstruct the shortest path

def get_shortest_path(previous, source, destination):

    path = []
    current = destination

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()

    if path[0] == source:
        return path

    return []


print("Shortest path function created successfully!")

# Select source and destination cities

source = "Hyderabad"
destination = "Delhi"

# Execute Dijkstra's algorithm
distances, previous = dijkstra(G, source)

# Find shortest path
shortest_path = get_shortest_path(
    previous, source, destination
)

print("Source City:", source)
print("Destination City:", destination)

print("\nShortest Path:")
print(" -> ".join(shortest_path))

print("\nTotal Shortest Distance:",
      distances[destination], "km")

# Display shortest distances to all cities

distance_df = pd.DataFrame({
    "City": list(distances.keys()),
    "Shortest Distance (km)": list(distances.values())
})

distance_df = distance_df.sort_values(
    "Shortest Distance (km)"
).reset_index(drop=True)

display(distance_df)

# Highlight the shortest path

plt.figure(figsize=(13, 9))

nx.draw(
    G, pos,
    with_labels=True,
    node_color="skyblue",
    node_size=2200,
    font_size=9,
    font_weight="bold",
    edge_color="gray"
)

# Identify shortest path edges
path_edges = list(zip(shortest_path, shortest_path[1:]))

# Highlight shortest path nodes
nx.draw_networkx_nodes(
    G, pos,
    nodelist=shortest_path,
    node_color="lightgreen",
    node_size=2200
)

# Highlight shortest path edges
nx.draw_networkx_edges(
    G, pos,
    edgelist=path_edges,
    edge_color="red",
    width=4
)

nx.draw_networkx_edge_labels(
    G, pos,
    edge_labels=nx.get_edge_attributes(G, "weight"),
    font_size=9
)

plt.title(
    f"Shortest Path: {source} to {destination}\n"
    f"Total Distance: {distances[destination]} km"
)

plt.axis("off")
plt.savefig(OUT / "dijkstra_14.png", bbox_inches="tight")
plt.close()

# Test cases for Dijkstra's algorithm

test_cases = [
    ("Hyderabad", "Delhi"),
    ("Hyderabad", "Chennai"),
    ("Mumbai", "Delhi"),
    ("Bangalore", "Kolkata"),
    ("Hyderabad", "Hyderabad")
]

test_results = []

for src, dest in test_cases:

    # Our implementation
    dist, prev = dijkstra(G, src)
    path = get_shortest_path(prev, src, dest)

    # NetworkX implementation for verification
    expected_distance = nx.dijkstra_path_length(
        G, src, dest, weight="weight"
    )

    test_results.append({
        "Source": src,
        "Destination": dest,
        "Shortest Path": " -> ".join(path),
        "Calculated Distance": dist[dest],
        "Expected Distance": expected_distance,
        "Test Result": (
            "PASS" if dist[dest] == expected_distance
            else "FAIL"
        )
    })

test_df = pd.DataFrame(test_results)

display(test_df)

print("\nTotal Test Cases:", len(test_df))
print("Passed:", (test_df["Test Result"] == "PASS").sum())
pd.DataFrame(edges, columns=["Source","Destination","Distance_km"]).to_csv(BASE / "Data" / "city_distances.csv", index=False)
distance_df.to_csv(OUT / "shortest_distances.csv", index=False)
test_df.to_csv(OUT / "dijkstra_test_results.csv", index=False)
