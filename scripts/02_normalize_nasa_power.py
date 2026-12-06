
import json
import csv
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_FILE = BASE_DIR / "data" / "raw" / "nasa_power_202610.json"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "nasa_power_202610.csv"

LATITUDE = 29.137756
LONGITUDE = 77.716220

def normalize_nasa_data():
    with open(RAW_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    parameters = data["properties"]["parameter"]

    temperature = parameters["T2M"]
    precipitation = parameters["PRECTOTCORR"]
    solar = parameters["ALLSKY_SFC_SW_DWN"]

    rows = []

    for date_key in sorted(temperature.keys()):
        def clean(value):
            return None if value == -999 else value

        rows.append({
            "observation_date": datetime.strptime(
                date_key, "%Y%m%d"
            ).date().isoformat(),
            "latitude": LATITUDE,
            "longitude": LONGITUDE,
            "temperature_c": clean(temperature[date_key]),
            "precipitation_mm": clean(precipitation[date_key]),
            "solar_radiation_kwh_m2": clean(solar[date_key]),
            "source": "NASA POWER",
            "source_file": "nasa_power_202610.json"
        })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    print("NASA normalization completed!")
    print(f"Records created: {len(rows)}")
    print(f"Output: {OUTPUT_FILE}")

if __name__ == "__main__":
    normalize_nasa_data()
