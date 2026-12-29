
import csv
import re
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = (
    PROJECT_DIR
    / "data"
    / "knowledge_base"
    / "retention_strategies.csv"
)

# Load retention knowledge base
with open(DATA_PATH, "r", encoding="utf-8", newline="") as file:
    strategies = list(csv.DictReader(file))


def search_strategies(customer_query):

    stop_words = {
        "the", "is", "has", "a", "an", "and", "with",
        "customer", "for", "to"
    }

    query_words = set(
        re.findall(r"\b[a-z0-9]+\b", customer_query.lower())
    ) - stop_words

    results = []

    for strategy in strategies:
        strategy_text = " ".join(
    str(value) for value in strategy.values()
).lower()



        strategy_words = set(
            re.findall(r"\b[a-z0-9]+\b", strategy_text)
        )

        score = len(query_words.intersection(strategy_words))

        if score > 0:
            results.append((score, strategy))

    results.sort(key=lambda item: item[0], reverse=True)

    return results[:3]


# Example customer situation
customer_query = (
    "Customer has low tenure, high monthly charges "
    "and month to month contract"
)

matches = search_strategies(customer_query)

print("\nCUSTOMER RETENTION STRATEGY RESULTS")

if matches:
    for score, strategy in matches:
        print("\nIssue:", strategy["Issue"])
        print("Recommended Action:", strategy["Recommended_Action"])
        print("Offer Guidance:", strategy["Offer_Guidance"])
        print("Follow Up:", strategy["Follow_Up"])
        print("Relevance Score:", score)
else:
    print("No matching strategies found.")
