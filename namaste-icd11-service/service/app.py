from fastapi import FastAPI
import csv
from pathlib import Path

app = FastAPI(title="NAMASTE ↔ ICD-11 Integration API")

# Load mappings from CSV
MAPPINGS_FILE = Path(__file__).parent / "mappings.csv.sample"
mappings = {}

if MAPPINGS_FILE.exists():
    with open(MAPPINGS_FILE, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            mappings[row["NAMASTE_CODE"]] = row["ICD11_CODE"]

@app.get("/map/{namaste_code}")
def map_code(namaste_code: str):
    """Map NAMASTE code to ICD-11"""
    icd_code = mappings.get(namaste_code)
    if icd_code:
        return {"NAMASTE": namaste_code, "ICD11": icd_code}
    return {"error": "Mapping not found"}

@app.get("/health")
def health_check():
    return {"status": "ok"}
