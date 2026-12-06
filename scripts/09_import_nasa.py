
import os
import pandas as pd
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

BASE = Path(__file__).resolve().parents[1]
load_dotenv(BASE / ".env")

url = URL.create(
    "postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(url)

FILE = BASE / "data/processed/nasa_power_202610.csv"
df = pd.read_csv(FILE)
df["observation_date"] = pd.to_datetime(df["observation_date"]).dt.date

with engine.begin() as conn:

    # Get primary parcel
    parcel_id = conn.execute(
        text("SELECT parcel_id FROM parcels WHERE parcel_id = 'P001'")
    ).scalar()

    if not parcel_id:
        raise ValueError("Primary parcel P001 not found. Import land records first.")

    # Avoid duplicate observations when rerunning
    conn.execute(
        text("""
            DELETE FROM climate_observations
            WHERE parcel_id = :parcel_id
              AND observation_date BETWEEN '2026-10-01' AND '2026-10-31'
        """),
        {"parcel_id": parcel_id}
    )

    for _, row in df.iterrows():
        conn.execute(
            text("""
                INSERT INTO climate_observations (
                    parcel_id, observation_date,
                    temperature_2m, precipitation_mm,
                    solar_radiation, latitude, longitude, source
                )
                VALUES (
                    :parcel_id, :date, :temperature,
                    :precipitation, :solar,
                    :latitude, :longitude, :source
                )
            """),
            {
                "parcel_id": parcel_id,
                "date": row["observation_date"],
                "temperature": row["temperature_c"],
                "precipitation": row["precipitation_mm"],
                "solar": row["solar_radiation_kwh_m2"],
                "latitude": row["latitude"],
                "longitude": row["longitude"],
                "source": row["source"]
            }
        )

print("NASA POWER data imported successfully!")
print("Observations imported:", len(df))
