# Pharmacovigilance NER Pipeline 💊

An end-to-end MLOps project that extracts medical entities (Drugs & Adverse Reactions) from unstructured text using BioBERT, Docker, and FastAPI.

## 🚀 Architecture
This project demonstrates a production-ready microservice architecture:
1.  **Model:** `d4data/biomedical-ner-all` (BioBERT based Token Classification).
2.  **Serving:** FastAPI (Asynchronous inference).
3.  **Infrastructure:** Docker & Docker Compose.
4.  **Pattern:** Decoupled Architecture (Model weights are separated from the code image using Volume Mapping).

## 📂 Project Structure
```bash
├── src/                # Source code
├── models/             # Model weights (Not in git, downloaded via script)
├── docker-compose.yml  # Orchestration
├── Dockerfile          # Container definition
├── main.py             # API Entry point
└── simulate_client.py  # Test script