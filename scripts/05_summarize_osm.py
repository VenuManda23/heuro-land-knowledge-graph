import json
from pathlib import Path
from collections import Counter

BASE = Path(__file__).resolve().parents[1]
FILE = BASE / "data/processed/osm_infrastructure.geojson"

with open(FILE, encoding="utf-8") as f:
    data = json.load(f)

features = data["features"]

print("Total features:", len(features))
print("\nFeature categories:")

categories = Counter()

for feature in features:
    p = feature["properties"]

    category = (
        p.get("railway")
        or p.get("highway")
        or p.get("waterway")
        or p.get("public_transport")
        or "other"
    )

    categories[category] += 1

for category, count in categories.most_common():
    print(f"{category}: {count}")

print("\nNamed infrastructure:")

for feature in features:
    p = feature["properties"]
    if p.get("name"):
        print(
            p["name"],
            "| Railway:", p.get("railway"),
            "| Highway:", p.get("highway"),
            "| Waterway:", p.get("waterway")
        )