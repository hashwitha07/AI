# Notebook cell 40
import networkx as nx

# Create directed knowledge graph

KG = nx.DiGraph()

for destination, info in travel_kb.items():

    KG.add_node(destination, category="Destination")

    for place in info["places"]:

        KG.add_node(place, category="Tourist Place")

        KG.add_edge(
            destination, place,
            relation="hasTouristPlace"
        )

    for food in info["food"]:

        KG.add_node(food, category="Food")

        KG.add_edge(
            destination, food,
            relation="hasFood"
        )

    for activity in info["activities"]:

        KG.add_node(activity, category="Activity")

        KG.add_edge(
            destination, activity,
            relation="offersActivity"
        )

print("Knowledge Graph created successfully!")
print("Total Nodes:", KG.number_of_nodes())
print("Total Relationships:", KG.number_of_edges())

# Notebook cell 41
# Knowledge Graph Visualization

category_colors = {
    "Destination": "skyblue",
    "Tourist Place": "lightgreen",
    "Food": "orange",
    "Activity": "pink"
}

node_colors = [
    category_colors[KG.nodes[node]["category"]]
    for node in KG.nodes()
]

plt.figure(figsize=(18, 14))

pos = nx.spring_layout(KG, seed=42, k=1.5)

nx.draw(
    KG,
    pos,
    with_labels=True,
    node_color=node_colors,
    node_size=1800,
    font_size=8,
    edge_color="gray",
    arrows=True
)

from matplotlib.patches import Patch

legend = [
    Patch(facecolor=color, label=category)
    for category, color in category_colors.items()
]

plt.legend(handles=legend, loc="upper right")

plt.title(
    "Travel Recommendation Knowledge Graph",
    fontsize=18
)

plt.axis("off")
plt.tight_layout()
plt.show()

# Notebook cell 42
# Display knowledge graph triples

triples = []

for subject, obj, data in KG.edges(data=True):

    triples.append({
        "Subject": subject,
        "Predicate": data["relation"],
        "Object": obj
    })

triples_df = pd.DataFrame(triples)

display(triples_df)

print("Total Knowledge Triples:", len(triples_df))

# Notebook cell 43
from rdflib import Graph, Namespace, Literal, RDF, URIRef
from urllib.parse import quote

# Create RDF Knowledge Graph

rdf_graph = Graph()

TRAVEL = Namespace("http://example.org/travel/")

rdf_graph.bind("travel", TRAVEL)

def entity_uri(name):
    return TRAVEL[quote(name.replace(" ", "_"))]

for destination, info in travel_kb.items():

    city = entity_uri(destination)

    rdf_graph.add((city, RDF.type, TRAVEL.Destination))

    for place in info["places"]:

        rdf_graph.add((
            city,
            TRAVEL.hasTouristPlace,
            entity_uri(place)
        ))

    for food in info["food"]:

        rdf_graph.add((
            city,
            TRAVEL.hasFood,
            entity_uri(food)
        ))

    for activity in info["activities"]:

        rdf_graph.add((
            city,
            TRAVEL.offersActivity,
            entity_uri(activity)
        ))

    daily_cost = (
        info["hotel"]
        + info["food_cost"]
        + info["transport"]
        + info["activities_cost"]
    )

    rdf_graph.add((
        city,
        TRAVEL.hasDailyCost,
        Literal(daily_cost)
    ))

print("RDF Knowledge Graph created successfully!")
print("Total RDF Triples:", len(rdf_graph))

# Notebook cell 44
# Query 1: Retrieve tourist places in Hyderabad

query1 = """
PREFIX travel: <http://example.org/travel/>

SELECT ?place
WHERE {
    travel:Hyderabad travel:hasTouristPlace ?place .
}
"""

print("Tourist Places in Hyderabad:")

for row in rdf_graph.query(query1):

    print(str(row.place).split("/")[-1].replace("_", " "))


# Query 2: Find destinations offering vegetarian food

query2 = """
PREFIX travel: <http://example.org/travel/>

SELECT ?destination
WHERE {
    ?destination travel:hasFood travel:Vegetarian .
}
"""

print("\nDestinations Offering Vegetarian Food:")

for row in rdf_graph.query(query2):

    print(str(row.destination).split("/")[-1])


# Query 3: Find affordable destinations

query3 = """
PREFIX travel: <http://example.org/travel/>

SELECT ?destination ?cost
WHERE {
    ?destination travel:hasDailyCost ?cost .
    FILTER (?cost <= 3000)
}
ORDER BY ?cost
"""

print("\nDestinations Under Rs. 3000 Per Day:")

for row in rdf_graph.query(query3):

    print(
        str(row.destination).split("/")[-1],
        "- Rs.", row.cost
    )

# Notebook cell 45
# Export RDF Knowledge Graph

rdf_graph.serialize(
    destination="Travel_Knowledge_Graph.ttl",
    format="turtle"
)

print("Knowledge Graph exported successfully!")
