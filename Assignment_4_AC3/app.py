from pathlib import Path
import matplotlib
matplotlib.use("Agg")
BASE = Path(__file__).resolve().parent
OUT = BASE / "outputs"
OUT.mkdir(exist_ok=True)
def display(value):
    print(value)


# Original notebook cell 3
import networkx as nx
import matplotlib.pyplot as plt
import pandas as pd
from collections import deque
from copy import deepcopy

print("Libraries imported successfully!")

# Original notebook cell 4
# List of 33 Telangana districts

districts = [
    "Adilabad",
    "Bhadradri Kothagudem",
    "Hanumakonda",
    "Hyderabad",
    "Jagtial",
    "Jangaon",
    "Jayashankar Bhupalpally",
    "Jogulamba Gadwal",
    "Kamareddy",
    "Karimnagar",
    "Khammam",
    "Kumuram Bheem Asifabad",
    "Mahabubabad",
    "Mahabubnagar",
    "Mancherial",
    "Medak",
    "Medchal-Malkajgiri",
    "Mulugu",
    "Nagarkurnool",
    "Nalgonda",
    "Narayanpet",
    "Nirmal",
    "Nizamabad",
    "Peddapalli",
    "Rajanna Sircilla",
    "Rangareddy",
    "Sangareddy",
    "Siddipet",
    "Suryapet",
    "Vikarabad",
    "Wanaparthy",
    "Warangal",
    "Yadadri Bhuvanagiri"
]

print("Total Districts:", len(districts))

for i, district in enumerate(districts, 1):
    print(i, district)

# Original notebook cell 5
# Available colors

colors = ["Red", "Green", "Blue", "Yellow"]

# Assign initial domains to every district

domains = {
    district: colors.copy()
    for district in districts
}

print("Available Colors:", colors)
print("Total Variables:", len(domains))

# Display initial domains
domain_df = pd.DataFrame({
    "District": districts,
    "Initial Domain": [
        ", ".join(domains[d]) for d in districts
    ]
})

display(domain_df)

# Original notebook cell 7
import geopandas as gpd
import requests

# Load updated Telangana district boundaries

url = (
    "https://cdn.jsdelivr.net/gh/"
    "udit-001/india-maps-data@2884453/"
    "geojson/states/telangana.geojson"
)

response = requests.get(url, timeout=120)
response.raise_for_status()

boundary_data = gpd.GeoDataFrame.from_features(
    response.json()["features"],
    crs="EPSG:4326"
)

print("Dataset loaded successfully!")
print("Total District Records:", len(boundary_data))

print("\nColumn Names:")
print(boundary_data.columns.tolist())

display(boundary_data.drop(columns="geometry"))

# Original notebook cell 8
fig, ax = plt.subplots(figsize=(10, 12))

boundary_data.plot(
    ax=ax,
    color="lightblue",
    edgecolor="black"
)

plt.title("Telangana District Boundaries")
plt.axis("off")
plt.savefig(OUT / "district_boundaries.png", bbox_inches="tight")
plt.close()

# Original notebook cell 9
print("Total Districts:", len(boundary_data))

print("\nColumn Names:")
print(boundary_data.columns.tolist())

print("\nDistrict Details:")
display(boundary_data.drop(columns="geometry"))

# Original notebook cell 10
import re
from difflib import get_close_matches

# Automatically identify the district name column
name_col = next(
    col for col in boundary_data.columns
    if col != "geometry"
    and "Narayanpet" in boundary_data[col].astype(str).values
)

# Normalize district names
def normalize(name):
    return re.sub(r"[^a-z]", "", name.lower())

name_mapping = {
    normalize(d): d for d in districts
}

# Update old district names
name_mapping.update({
    "warangalurban": "Hanumakonda",
    "warangalrural": "Warangal",
    "jayashankarbhupalapally": "Jayashankar Bhupalpally",
    "komarambheemasifabad": "Kumuram Bheem Asifabad"
})

def match_district(name):
    key = normalize(name)

    if key in name_mapping:
        return name_mapping[key]

    matches = get_close_matches(
        key, name_mapping.keys(), n=1, cutoff=0.75
    )

    return name_mapping[matches[0]] if matches else name

boundary_data["District"] = boundary_data[name_col].apply(
    match_district
)

print("Total Districts:", len(boundary_data))
print("Unique Districts:", boundary_data["District"].nunique())

print("Missing Districts:",
      set(districts) - set(boundary_data["District"]))

print("Unmatched Districts:",
      set(boundary_data["District"]) - set(districts))

display(boundary_data[[name_col, "District"]])

# Original notebook cell 11
# Verify district names before creating the graph
assert len(boundary_data) == 33
assert boundary_data["District"].nunique() == 33
assert set(boundary_data["District"]) == set(districts)

# Create an undirected graph
G = nx.Graph()
G.add_nodes_from(districts)

# Convert coordinates to metres
geo = boundary_data.to_crs("EPSG:32644").copy()

# Repair invalid geometries
geo["geometry"] = geo.geometry.make_valid()
geo = geo.reset_index(drop=True)

# Identify districts sharing boundaries
for i in range(len(geo)):

    for j in range(i + 1, len(geo)):

        geom1 = geo.geometry.iloc[i]
        geom2 = geo.geometry.iloc[j]

        shared_boundary = geom1.boundary.intersection(
            geom2.boundary
        )

        if shared_boundary.length > 0:

            G.add_edge(
                geo["District"].iloc[i],
                geo["District"].iloc[j]
            )

# Create adjacency dictionary
neighbours = {
    district: list(G.neighbors(district))
    for district in districts
}

print("Total Districts:", G.number_of_nodes())
print("Total Adjacency Connections:", G.number_of_edges())
print("Connected Graph:", nx.is_connected(G))
print("Isolated Districts:", list(nx.isolates(G)))

# Original notebook cell 12
adjacency_df = pd.DataFrame({
    "District": districts,
    "Number of Neighbours": [
        len(neighbours[d]) for d in districts
    ],
    "Neighbouring Districts": [
        ", ".join(neighbours[d]) for d in districts
    ]
})

display(adjacency_df)
adjacency_df.to_csv(OUT / "district_adjacency.csv", index=False)

# Original notebook cell 13
assert G.number_of_nodes() == 33
assert nx.is_connected(G)
assert len(list(nx.isolates(G))) == 0

print("Graph validation: PASS")

# Original notebook cell 14
# REVISE function

def revise(domains, Xi, Xj):

    revised = False

    for x in domains[Xi].copy():

        # Check for a compatible color
        if not any(x != y for y in domains[Xj]):

            domains[Xi].remove(x)
            revised = True

    return revised


print("REVISE function implemented successfully!")

# Original notebook cell 15
# AC-3 Algorithm

def ac3(domains, neighbours):

    # Initialize queue with all directed arcs
    queue = deque(
        (Xi, Xj)
        for Xi in neighbours
        for Xj in neighbours[Xi]
    )

    while queue:

        Xi, Xj = queue.popleft()

        if revise(domains, Xi, Xj):

            # Check for empty domain
            if len(domains[Xi]) == 0:
                return False

            # Add affected neighbouring arcs
            for Xk in neighbours[Xi]:

                if Xk != Xj:
                    queue.append((Xk, Xi))

    return True


print("AC-3 algorithm implemented successfully!")

# Original notebook cell 16
# Copy original domains
ac3_domains = deepcopy(domains)

# Execute AC-3
consistent = ac3(ac3_domains, neighbours)

print("Arc Consistency:", consistent)

print("Total Values Before AC-3:",
      sum(len(d) for d in domains.values()))

print("Total Values After AC-3:",
      sum(len(d) for d in ac3_domains.values()))

display(pd.DataFrame({
    "District": districts,
    "Domain After AC-3": [
        ", ".join(ac3_domains[d])
        for d in districts
    ]
}))

# Original notebook cell 17
# Demonstrate AC-3 constraint propagation

demo_domains = deepcopy(domains)

# Assign Red to Hyderabad
demo_domains["Hyderabad"] = ["Red"]

# Apply AC-3
result = ac3(demo_domains, neighbours)

print("Arc Consistency:", result)
print("Hyderabad:", demo_domains["Hyderabad"])

print("\nDomains of Hyderabad's Neighbours:")

for district in neighbours["Hyderabad"]:
    print(district, ":", demo_domains[district])

print("\nTotal Values Removed:",
      132 - sum(len(d) for d in demo_domains.values()))

# Original notebook cell 19
# Backtracking Search with AC-3 and MRV

def backtracking(current_domains):

    # Check for empty domains
    if any(len(d) == 0
           for d in current_domains.values()):
        return None

    # Check whether all districts are assigned
    if all(len(d) == 1
           for d in current_domains.values()):

        return {
            district: values[0]
            for district, values
            in current_domains.items()
        }

    # Select district using MRV heuristic
    variable = min(
        (d for d in current_domains
         if len(current_domains[d]) > 1),
        key=lambda d: len(current_domains[d])
    )

    # Try each available color
    for color in current_domains[variable]:

        new_domains = deepcopy(current_domains)

        new_domains[variable] = [color]

        # Apply constraint propagation
        if ac3(new_domains, neighbours):

            result = backtracking(new_domains)

            if result is not None:
                return result

    return None


print("Backtracking algorithm implemented successfully!")

# Original notebook cell 20
import time

# Measure execution time
start_time = time.perf_counter()

# Solve graph coloring problem
solution = backtracking(deepcopy(ac3_domains))

end_time = time.perf_counter()

if solution is not None:

    print("Graph coloring successful!")
    print("Total Districts Colored:", len(solution))
    print("Number of Colors Used:",
          len(set(solution.values())))

    print("Execution Time:",
          round(end_time - start_time, 6),
          "seconds")

    coloring_df = pd.DataFrame({
        "District": districts,
        "Assigned Color": [
            solution[d] for d in districts
        ]
    })

    display(coloring_df)

else:
    print("No valid coloring solution found.")

# Original notebook cell 21
# Validate graph coloring constraints

if solution is not None:

    conflicts = [
        (district1, district2)
        for district1, district2 in G.edges()
        if solution[district1] == solution[district2]
    ]

    print("Total Districts:", len(solution))
    print("Total Constraints:", G.number_of_edges())
    print("Color Conflicts:", len(conflicts))

    if len(conflicts) == 0:
        print("Graph Coloring Validation: PASS")
    else:
        print("Graph Coloring Validation: FAIL")
        print("Conflicting Districts:", conflicts)

else:
    print("No solution available for validation.")

# Original notebook cell 22
from matplotlib.patches import Patch

# Define visualization colors
color_map = {
    "Red": "#FF6666",
    "Green": "#66CC66",
    "Blue": "#6699FF",
    "Yellow": "#FFDD55"
}

# Assign colors to district boundaries
boundary_data["Assigned_Color"] = (
    boundary_data["District"].map(solution)
)

boundary_data["Plot_Color"] = (
    boundary_data["Assigned_Color"].map(color_map)
)

# Plot Telangana map
fig, ax = plt.subplots(figsize=(14, 16))

boundary_data.plot(
    ax=ax,
    color=boundary_data["Plot_Color"],
    edgecolor="black",
    linewidth=0.8
)

# Add district names
for _, row in boundary_data.iterrows():

    point = row.geometry.representative_point()

    ax.text(
        point.x,
        point.y,
        row["District"],
        fontsize=7,
        ha="center",
        fontweight="bold"
    )

# Create legend
legend_elements = [
    Patch(facecolor=value, edgecolor="black", label=key)
    for key, value in color_map.items()
]

ax.legend(
    handles=legend_elements,
    loc="upper right",
    title="Assigned Colors"
)

plt.title(
    "Telangana District Map Coloring Using AC-3 and Backtracking",
    fontsize=16,
    fontweight="bold"
)

plt.axis("off")
plt.tight_layout()
plt.savefig(OUT / "district_coloring.png", bbox_inches="tight")
plt.close()

# Original notebook cell 23
# Generate geographical positions for graph nodes

positions = {}

for _, row in boundary_data.iterrows():

    point = row.geometry.representative_point()

    positions[row["District"]] = (point.x, point.y)

# Assign node colors
node_colors = [
    color_map[solution[district]]
    for district in G.nodes()
]

plt.figure(figsize=(16, 14))

nx.draw(
    G,
    positions,
    with_labels=True,
    node_color=node_colors,
    node_size=1200,
    font_size=7,
    font_weight="bold",
    edge_color="gray",
    edgecolors="black",
    width=1.2
)

plt.title(
    "Telangana District Adjacency Graph",
    fontsize=16,
    fontweight="bold"
)

plt.legend(handles=legend_elements)
plt.axis("off")
plt.savefig(OUT / "adjacency_graph.png", bbox_inches="tight")
plt.close()

# Original notebook cell 24
# Count districts assigned to each color

color_counts = (
    pd.Series(solution)
    .value_counts()
    .reindex(colors, fill_value=0)
)

display(color_counts.to_frame("Number of Districts"))

# Plot color distribution

plt.figure(figsize=(8, 5))

bars = plt.bar(
    color_counts.index,
    color_counts.values,
    color=[color_map[c] for c in color_counts.index],
    edgecolor="black"
)

plt.bar_label(bars)

plt.title("Color Distribution of Telangana Districts")
plt.xlabel("Assigned Colors")
plt.ylabel("Number of Districts")
plt.savefig(OUT / "color_distribution.png", bbox_inches="tight")
plt.close()

print("Total Districts:", color_counts.sum())

# Original notebook cell 26
# Test AC-3 with conflicting neighbouring districts

conflict_domains = deepcopy(domains)

district1, district2 = next(iter(G.edges()))

conflict_domains[district1] = ["Red"]
conflict_domains[district2] = ["Red"]

conflict_detected = not ac3(
    conflict_domains, neighbours
)

# Final test cases

test_cases = {
    "All 33 districts available":
        G.number_of_nodes() == 33,

    "Graph is connected":
        nx.is_connected(G),

    "All districts assigned colors":
        set(solution.keys()) == set(districts),

    "Only valid colors assigned":
        all(c in colors for c in solution.values()),

    "No adjacent districts have same color":
        all(solution[a] != solution[b]
            for a, b in G.edges()),

    "AC-3 initial consistency":
        consistent == True,

    "AC-3 detects conflicting assignments":
        conflict_detected,

    "AC-3 removes Red from Hyderabad neighbours":
        all("Red" not in demo_domains[d]
            for d in neighbours["Hyderabad"]),

    "Maximum four colors used":
        len(set(solution.values())) <= 4,

    "All districts included in colored map":
        boundary_data["Assigned_Color"].notna().all()
}

test_df = pd.DataFrame({
    "Test Case": list(test_cases.keys()),
    "Result": [
        "PASS" if result else "FAIL"
        for result in test_cases.values()
    ]
})

display(test_df)

print("Total Test Cases:", len(test_df))
print("Passed:", (test_df["Result"] == "PASS").sum())
print("Failed:", (test_df["Result"] == "FAIL").sum())
test_df.to_csv(OUT / "test_results.csv", index=False)

# Original notebook cell 27
# Final performance summary

summary_df = pd.DataFrame({
    "Parameter": [
        "Total Districts",
        "Total Adjacency Constraints",
        "Available Colors",
        "Colors Used",
        "Color Conflicts",
        "Search Algorithm",
        "Heuristic",
        "Constraint Propagation",
        "Execution Time (seconds)",
        "Test Cases Passed"
    ],

    "Result": [
        G.number_of_nodes(),
        G.number_of_edges(),
        len(colors),
        len(set(solution.values())),
        len(conflicts),
        "Backtracking",
        "Minimum Remaining Values",
        "AC-3",
        round(end_time - start_time, 6),
        str((test_df["Result"] == "PASS").sum()) + "/10"
    ]
})

display(summary_df)
summary_df.to_csv(OUT / "performance_summary.csv", index=False)

# Original notebook cell 28
# Save final district coloring results

coloring_df.to_csv(
    OUT / "Telangana_District_Coloring.csv",
    index=False
)

print("Results saved successfully!")
