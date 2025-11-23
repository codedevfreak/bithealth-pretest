from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI(
    title="Bithealth Case 3 API",
    description="Simple FastAPI for patient data",
    version="1.0"
)

# Model input
class Patient(BaseModel):
    id: int
    name: str
    age: int
    symptoms: List[str]

# Temporary storage
DB = []

@app.get("/")
def root():
    return {"message": "API is running"}

# Add new patient
@app.post("/patients/")
def add_patient(patient: Patient):
    DB.append(patient.dict())
    return {"status": "success", "stored": patient}

# Get all patients
@app.get("/patients/")
def get_all_patients():
    return DB

# Summary info
@app.get("/patients/summary")
def summary():
    if not DB:
        return {"total": 0, "avg_age": None}

    ages = [p["age"] for p in DB]
    avg_age = sum(ages) / len(ages)

    return {
        "total": len(DB),
        "avg_age": avg_age
    }
