import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
FILE = BASE / "data/processed/land_records.csv"

df = pd.read_csv(FILE, dtype={
    "khata_no": str,
    "village_code": str,
    "tehsil_code": str,
    "district_code": str
})

print("Total parcel records:", len(df))
print("\nPrimary parcel:")
print(df[df["khasra_no"] == 798].to_string(index=False))

area = df.loc[df["khasra_no"] == 798, "area_hectare"].iloc[0]
print(f"\nArea conversion: {area} hectare = {area * 10000:.0f} square metres")

assert area == 0.025
assert area * 10000 == 250

print("\nLand record validation successful!")