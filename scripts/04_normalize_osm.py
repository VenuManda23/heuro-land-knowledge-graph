
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
RAW = BASE / "data/raw/osm_infrastructure_20261206.json"
OUT = BASE / "data/processed/osm_infrastructure.geojson"

with open(RAW, encoding="utf-8") as f:
    data = json.load(f)

features = []

for item in data["elements"]:
    tags = item.get("tags", {})

    if item["type"] == "node":
        coordinates = [item["lon"], item["lat"]]
        geometry = {
            "type": "Point",
            "coordinates": coordinates
        }

    elif item["type"] == "way" and item.get("geometry"):
        coordinates = [
            [point["lon"], point["lat"]]
            for point in item["geometry"]
        ]

        if len(coordinates) < 2:
            continue

        geometry = {
            "type": "LineString",
            "coordinates": coordinates
        }
    else:
        continue

    features.append({
        "type": "Feature",
        "geometry": geometry,
        "properties": {
            "osm_id": item["id"],
            "osm_type": item["type"],
            "name": tags.get("name"),
            "highway": tags.get("highway"),
            "railway": tags.get("railway"),
            "waterway": tags.get("waterway"),
            "public_transport": tags.get("public_transport"),
            "other_tags": tags
        }
    })

OUT.parent.mkdir(parents=True, exist_ok=True)

with open(OUT, "w", encoding="utf-8") as f:
    json.dump({
        "type": "FeatureCollection",
        "features": features
    }, f, ensure_ascii=False, indent=2)

print("OSM normalization complete!")
print("Raw elements:", len(data["elements"]))
print("Normalized features:", len(features))
print("Saved:", OUT)
