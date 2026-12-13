# Notebook cell 29
# Install and import required libraries


import requests
import pandas as pd
from rdflib import Graph, RDF, OWL

# Load W3C Wine Ontology

wine_graph = Graph()

wine_url = "https://www.w3.org/TR/owl-guide/wine.rdf"

try:
    response = requests.get(wine_url, timeout=30)
    response.raise_for_status()

    wine_graph.parse(
        data=response.content,
        format="xml"
    )

    print("Wine Ontology loaded successfully!")
    print("Total RDF Triples:", len(wine_graph))

    wine_classes = list(
        wine_graph.subjects(RDF.type, OWL.Class)
    )

    print("Total Ontology Classes:", len(wine_classes))

    print("\nSample Wine Ontology Classes:")

    for item in wine_classes[:15]:
        print(str(item).split("#")[-1])

except Exception as e:
    print("Ontology loading failed:", e)

# Notebook cell 30
# Local travel knowledge base

travel_kb = {
    "Goa": {
        "activities": ["Beach", "Adventure", "Relaxation"],
        "places": ["Baga Beach", "Fort Aguada", "Old Goa"],
        "food": ["Seafood", "Vegetarian"],
        "hotel": 1800,
        "food_cost": 700,
        "transport": 500,
        "activities_cost": 600,
        "wine_experience": False
    },

    "Hyderabad": {
        "activities": ["History", "Culture", "Shopping"],
        "places": ["Charminar", "Golconda Fort", "Salar Jung Museum"],
        "food": ["Biryani", "Vegetarian"],
        "hotel": 1500,
        "food_cost": 500,
        "transport": 400,
        "activities_cost": 300,
        "wine_experience": False
    },

    "Jaipur": {
        "activities": ["History", "Culture", "Shopping"],
        "places": ["Amber Fort", "Hawa Mahal", "City Palace"],
        "food": ["Vegetarian", "Traditional Food"],
        "hotel": 1600,
        "food_cost": 500,
        "transport": 400,
        "activities_cost": 400,
        "wine_experience": False
    },

    "Manali": {
        "activities": ["Nature", "Adventure", "Mountains"],
        "places": ["Solang Valley", "Hadimba Temple", "Old Manali"],
        "food": ["Vegetarian", "Traditional Food"],
        "hotel": 1700,
        "food_cost": 600,
        "transport": 600,
        "activities_cost": 800,
        "wine_experience": False
    },

    "Nashik": {
        "activities": ["Nature", "Culture", "Relaxation"],
        "places": ["Sula Vineyards", "Pandavleni Caves", "Trimbakeshwar"],
        "food": ["Vegetarian", "Traditional Food"],
        "hotel": 1600,
        "food_cost": 600,
        "transport": 400,
        "activities_cost": 500,
        "wine_experience": True
    },

    "Mysuru": {
        "activities": ["History", "Culture", "Nature"],
        "places": ["Mysore Palace", "Chamundi Hills", "Brindavan Gardens"],
        "food": ["Vegetarian", "Traditional Food"],
        "hotel": 1300,
        "food_cost": 400,
        "transport": 350,
        "activities_cost": 300,
        "wine_experience": False
    }
}

print("Travel Knowledge Base created!")
print("Total Destinations:", len(travel_kb))

# Notebook cell 31
# Convert knowledge base into a table

travel_data = []

for destination, info in travel_kb.items():

    daily_cost = (
        info["hotel"]
        + info["food_cost"]
        + info["transport"]
        + info["activities_cost"]
    )

    travel_data.append({
        "Destination": destination,
        "Activities": ", ".join(info["activities"]),
        "Tourist Places": ", ".join(info["places"]),
        "Food": ", ".join(info["food"]),
        "Daily Cost (INR)": daily_cost,
        "Wine Experience": info["wine_experience"]
    })

travel_df = pd.DataFrame(travel_data)

display(travel_df)

# Notebook cell 32
# Retrieve destination information from Wikidata

wikidata_url = "https://www.wikidata.org/w/api.php"

wikidata_info = {}

for destination in travel_kb:

    params = {
        "action": "wbsearchentities",
        "search": destination,
        "language": "en",
        "format": "json",
        "limit": 1
    }

    try:
        response = requests.get(
            wikidata_url,
            params=params,
            timeout=15,
            headers={"User-Agent": "AcademicTravelPlanner/1.0"}
        )

        response.raise_for_status()
        data = response.json()

        if data.get("search"):

            item = data["search"][0]

            wikidata_info[destination] = {
                "Wikidata ID": item["id"],
                "Description": item.get("description", ""),
                "Source": item.get("concepturi", "")
            }

    except Exception as e:
        print(destination, ":", e)

wikidata_df = pd.DataFrame.from_dict(
    wikidata_info, orient="index"
)

display(wikidata_df)

# Notebook cell 33
# Wine and food recommendation rules

wine_pairings = {
    "Seafood": "WhiteWine",
    "Vegetarian": "WhiteWine",
    "Biryani": "RoseWine",
    "Traditional Food": "RedWine"
}

# Extract available classes from the existing ontology

ontology_classes = {
    str(item).split("#")[-1]
    for item in wine_graph.subjects(RDF.type, OWL.Class)
}

def recommend_wine(food):

    wine = wine_pairings.get(food, "WhiteWine")

    if wine in ontology_classes:
        return wine

    return "Wine category not verified in ontology"


print("Wine and Food Recommendations:")

for food in wine_pairings:
    print(food, ":", recommend_wine(food))

# Notebook cell 34
# Personalized Travel Recommendation Engine

def recommend_destinations(
    budget, days, interests, food, wine_interest=False
):

    if days <= 0 or budget <= 0:
        raise ValueError("Budget and days must be positive")

    recommendations = []

    for destination, info in travel_kb.items():

        daily_cost = (
            info["hotel"]
            + info["food_cost"]
            + info["transport"]
            + info["activities_cost"]
        )

        total_cost = daily_cost * days

        # Budget constraint
        if total_cost > budget:
            continue

        score = 0

        # Activity preference matching
        for interest in interests:
            if interest in info["activities"]:
                score += 3

        # Food preference matching
        if food in info["food"]:
            score += 2

        # Wine experience preference
        if wine_interest and info["wine_experience"]:
            score += 2

        recommendations.append({
            "Destination": destination,
            "Preference Score": score,
            "Daily Cost": daily_cost,
            "Total Cost": total_cost,
            "Remaining Budget": budget - total_cost
        })

    recommendations.sort(
        key=lambda x: (
            -x["Preference Score"],
            x["Total Cost"]
        )
    )

    return pd.DataFrame(recommendations)


print("Recommendation engine implemented successfully!")

# Notebook cell 35
# Generate personalized day-wise itinerary

def generate_itinerary(destination, days, food,
                       wine_interest=False):

    info = travel_kb[destination]

    print("PERSONALIZED TRAVEL PLAN")
    print("=" * 45)

    print("Destination:", destination)
    print("Duration:", days, "days")

    description = wikidata_info.get(
        destination, {}
    ).get("Description", "Not available")

    print("Description:", description)

    selected_food = (
        food if food in info["food"]
        else info["food"][0]
    )

    print("Recommended Food:", selected_food)

    print("\nDAY-WISE ITINERARY")

    for day in range(1, days + 1):

        place = info["places"][
            (day - 1) % len(info["places"])
        ]

        activity = info["activities"][
            (day - 1) % len(info["activities"])
        ]

        print(f"\nDay {day}")
        print("Tourist Place:", place)
        print("Activity:", activity)
        print("Food:", selected_food)

    if wine_interest and info["wine_experience"]:
        print("\nWine Category:",
              recommend_wine(selected_food))

    expenses = {
        "Accommodation": info["hotel"] * days,
        "Food": info["food_cost"] * days,
        "Local Transport": info["transport"] * days,
        "Activities": info["activities_cost"] * days
    }

    print("\nESTIMATED EXPENSES")

    for category, cost in expenses.items():
        print(category, ": Rs.", cost)

    print("\nTotal Estimated Cost: Rs.",
          sum(expenses.values()))

    return expenses


print("Itinerary generator implemented successfully!")

# Notebook cell 36
# Sample user preferences

budget = 15000
days = 3

interests = ["History", "Culture"]
food = "Vegetarian"
wine_interest = False

# Generate recommendations

recommendations_df = recommend_destinations(
    budget,
    days,
    interests,
    food,
    wine_interest
)

print("RECOMMENDED DESTINATIONS")

display(recommendations_df)

# Generate itinerary for best destination

if not recommendations_df.empty:

    best_destination = (
        recommendations_df.iloc[0]["Destination"]
    )

    expenses = generate_itinerary(
        best_destination,
        days,
        food,
        wine_interest
    )

else:
    print("No destination matches your budget.")

# Notebook cell 37
# Expense distribution visualization

if not recommendations_df.empty:

    plt.figure(figsize=(7, 7))

    plt.pie(
        expenses.values(),
        labels=expenses.keys(),
        autopct="%1.1f%%",
        startangle=90,
        colors=[
            "skyblue",
            "lightgreen",
            "orange",
            "lightcoral"
        ]
    )

    plt.title("Estimated Travel Expense Distribution")
    plt.show()

# Notebook cell 38
# Travel Planner Test Cases

test1 = recommend_destinations(
    15000, 3, ["History", "Culture"], "Vegetarian"
)

test2 = recommend_destinations(
    1000, 3, ["Nature"], "Vegetarian"
)

test3 = recommend_destinations(
    20000, 3, ["Beach", "Adventure"], "Seafood"
)

test4 = recommend_destinations(
    20000, 3, ["Nature", "Relaxation"],
    "Vegetarian", True
)

travel_tests = {
    "History and Culture Recommendation":
        not test1.empty
        and test1.iloc[0]["Destination"] == "Mysuru",

    "Insufficient Budget":
        test2.empty,

    "Beach and Seafood Recommendation":
        not test3.empty
        and test3.iloc[0]["Destination"] == "Goa",

    "Wine Experience Recommendation":
        not test4.empty
        and test4.iloc[0]["Destination"] == "Nashik",

    "Budget Constraint":
        (test1["Total Cost"] <= 15000).all()
}

travel_test_df = pd.DataFrame({
    "Test Case": list(travel_tests.keys()),
    "Result": [
        "PASS" if result else "FAIL"
        for result in travel_tests.values()
    ]
})

display(travel_test_df)

print("Total Tests:", len(travel_tests))
print("Passed:", sum(travel_tests.values()))
