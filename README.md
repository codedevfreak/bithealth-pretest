# Bithealth AI Pre Test — Technical Submission

This repository contains the complete technical implementation for the Bithealth AI Pre Test, covering data processing, SQL query design, and API development using FastAPI.

Repositori ini berisi implementasi lengkap untuk Bithealth AI Pre Test, mencakup data processing, rancangan query SQL, dan pengembangan API menggunakan FastAPI.

---

## 1. Overview / Ringkasan

Assessment components:
- Case 1 — Data Processing (Pandas)
- Case 2 — SQL Query Execution (SQLite)
- Case 3 — FastAPI Web Service + API Testing

---

## 2. Project Structure / Struktur Proyek

bithealth_test/
│
├── Case 1.ipynb
├── Case 2.ipynb
├── Case 3.ipynb
│
├── patients.csv
├── filtered_patients.csv
├── case2_query.sql
│
└── app/
    └── main.py

---

## 3. Environment Setup / Persiapan Lingkungan

### Conda
conda create -n bithealth-test python=3.10 -y
conda activate bithealth-test

### Install Dependencies
pip install -r requirements.txt

---

## 4. Case 1 — Data Processing (Pandas)

EN: Load, clean, filter, and export patient data.  
ID: Melakukan load, pembersihan, filter, dan export data pasien.

---

## 5. Case 2 — SQL Query Execution (SQLite)

EN: Build mock SQLite DB, create tables, insert sample data, load SQL file, execute query.  
ID: Membuat DB SQLite sederhana, tabel, data contoh, memuat SQL file, dan menjalankan query.

---

## 6. Case 3 — FastAPI Web Service

Run API:
uvicorn app.main:app --reload

Swagger:
http://127.0.0.1:8000/docs

Endpoints:
- GET / → API health check
- POST /patients/ → Add patient
- GET /patients/ → Get all patients
- GET /patients/summary → Summary

---

## 7. Requirements

See requirements.txt

---

## 8. Enterprise Standards (Keamanan & Kualitas)

- Local-only execution
- PII-safe (synthetic data)
- Clean modular structure
- Reproducible via notebooks

---

## Author
codedevfreak  
FastAPI + Data Engineering  
