
from pathlib import Path
from datetime import datetime, timezone

import requests

# Project directories
BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

# Mataur village coordinates
LATITUDE = 29.137756
LONGITUDE = 77.716220

# NASA POWER API
API_URL = "https://power.larc.nasa.gov/api/temporal/daily/point"

PARAMETERS = {
    "parameters": "T2M,PRECTOTCORR,ALLSKY_SFC_SW_DWN",
    "community": "AG",
    "longitude": LONGITUDE,
    "latitude": LATITUDE,
    "start": "20261001",
    "end": "20261031",
    "format": "JSON"
}


def acquire_nasa_data():
    print("Connecting to NASA POWER API...")

    response = requests.get(
        API_URL,
        params=PARAMETERS,
        timeout=60
    )

    response.raise_for_status()

    # Preserve the original API response without modification
    output_file = RAW_DIR / "nasa_power_202610.json"

    output_file.write_bytes(response.content)

    print("NASA data acquired successfully!")
    print(f"HTTP status: {response.status_code}")
    print(f"Saved to: {output_file}")
    print(f"Downloaded at (UTC): {datetime.now(timezone.utc).isoformat()}")


if __name__ == "__main__":
    acquire_nasa_data()
