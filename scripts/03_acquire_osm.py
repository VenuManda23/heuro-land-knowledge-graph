
from pathlib import Path
from datetime import datetime, timezone
import requests
import json

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

LAT = 29.137756
LON = 77.716220

ENDPOINTS = [
    "https://ovp.dresel.systems/api-as/interpreter"
]

QUERY = f"""
[out:json][timeout:90];
(
  way(around:2000,{LAT},{LON})[highway];
  way(around:2000,{LAT},{LON})[railway];
  way(around:2000,{LAT},{LON})[waterway];
  node(around:2000,{LAT},{LON})[railway];
  node(around:2000,{LAT},{LON})[public_transport];
);
out center geom;
"""

def acquire_osm():
    headers = {
        "User-Agent": "HeuroLandKnowledgeGraph/1.0 (educational project)",
        "Accept": "application/json"
    }

    for endpoint in ENDPOINTS:
        try:
            print(f"Trying: {endpoint}")

            response = requests.post(
                endpoint,
                data={"data": QUERY},
                headers=headers,
                timeout=150
            )

            response.raise_for_status()
            data = response.json()

            output = RAW_DIR / "osm_infrastructure_20261206.json"

            with open(output, "w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=2)

            print("\nSUCCESS!")
            print("Features:", len(data.get("elements", [])))
            print("Saved:", output)
            print("UTC:", datetime.now(timezone.utc).isoformat())
            return

        except requests.RequestException as error:
            print("Server failed:", error)

    print("\nAll servers failed. Try again later.")

if __name__ == "__main__":
    acquire_osm()
