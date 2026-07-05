
# 🏥 Unified Multi-Disease Risk Assessment and Personalized Diet Recommendation System

![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.110-009688.svg?logo=fastapi)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32-FF4B4B.svg?logo=streamlit)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.3-F7931E.svg?logo=scikit-learn)

## 📋 Overview

The **Unified Multi-Disease Risk Assessment System** is a production-ready clinical decision-support framework. It takes heterogeneous medical data for 8 distinct diseases, harmonizes them into a unified feature space, predicts both the *presence* and *severity* of each disease, and provides **explainable** insights. Furthermore, it integrates a sophisticated, constraint-based **Diet Recommendation Engine** that generates personalized, region-aware meal plans that strictly adhere to clinical nutritional guidelines.

---

## ✨ Key Features

- **Data Harmonization Pipeline:** Ingests raw clinical data from 8 different sources (Diabetes, Heart Disease, CKD, Hypertension, Obesity, Liver Disease, NAFLD, General Symptoms) and maps them to a single robust `UnifiedHealthRecord` schema.
- **Severity Engine:** Employs deterministic clinical rules (e.g., eGFR, HbA1c, BMI thresholds) to classify disease severity into 4 tiers (Healthy, Mild, Moderate, Severe).
- **Machine Learning Layer:** Uses advanced Random Forest Classifiers trained on harmonized data (with handling for class imbalances) to predict binary disease risks and severity likelihoods.
- **Explainability:** Provides natural language justifications for predictions, highlights top predictive features, and computes the patient's deviance from healthy population baselines.
- **Dietary Constraints:** Recommends food based on strict medical limits (e.g., Phosphorus/Potassium limits for Severe CKD, Glycemic Index limits for Diabetes).
- **Modern Stack:** Features a highly decoupled architecture with a **FastAPI** backend and an interactive **React** UI built with Vite and vanilla CSS glassmorphism.

---

## 🏗️ Project Architecture

```text
multi_disease_system/
│
├── api/                  # FastAPI backend routes and schemas
├── data/                 # Raw and processed CSV datasets
├── diet/                 # Food database and constraint rules logic
├── frontend/             # React web application (Vite)
├── harmonizers/          # Pipeline to convert raw sources to UnifiedHealthRecord
├── models/               # Scikit-learn disease models and orchestration engine
├── pipeline/             # Master run script (trains and evaluates models)
├── schema/               # Pydantic data schemas
├── severity/             # Deterministic severity calculation logic
├── tests/                # Pytest suites for business logic
├── config.yaml           # Global hyperparameters and constraints
└── requirements.txt      # Python dependencies
```

---

## 🚀 Getting Started

### Prerequisites

- Node.js (v18+) and npm
- Python 3.10 or higher
- pip (Python package installer)

### 1. Installation

Clone the repository and set up a virtual environment:

```bash
git clone <repository_url>
cd multi_disease_system

# Create and activate virtual environment (Windows)
python -m venv venv
venv\Scripts\activate

# For Linux/Mac:
# source venv/bin/activate

# Install all dependencies
pip install -r requirements.txt
```

### 2. Run the Data & Training Pipeline

Before starting the API or UI, you must execute the master pipeline. This generates synthetic datasets (if raw ones are missing), harmonizes them, trains the 16 Random Forest models, and saves evaluation metrics.

```bash
# Ensure you are at the project root
set PYTHONPATH=. 
python pipeline/run_pipeline.py
```

*(Note: Use `export PYTHONPATH=.` on Linux/Mac instead of `set`)*

### 3. Start the Backend API

Start the FastAPI server. It will load the trained joblib models and diet engine into memory.

```bash
set PYTHONPATH=. 
uvicorn api.main:app --reload
```

- **Swagger Documentation:** Navigate to [http://localhost:8000/docs](http://localhost:8000/docs) to view interactive API documentation and test endpoints.

### 4. Launch the React Dashboard

Open a new terminal window, navigate to the `frontend` folder, install dependencies, and start the Vite dev server:

```bash
cd frontend
npm install
npm run dev
```

This will open the unified React dashboard (typically at <http://localhost:5173>), allowing you to run patient assessments, view diet plans, and check model metrics.

---

## 🧪 Testing

The codebase has high test coverage for critical business logic (severity rules, data mapping, diet constraints). Run the test suite via pytest:

```bash
set PYTHONPATH=. 
pytest tests/ -v
```

---

## 📖 API Endpoints Summary

| Method | Endpoint | Description |
| --- | --- | --- |
| `POST` | `/api/v1/assess` | Submit a patient profile and receive risks, severity, and explanations for 8 diseases. |
| `POST` | `/api/v1/recommend-diet` | Get food recommendations based on meal type and strict clinical constraints. |
| `POST` | `/api/v1/daily-plan` | Generate a full daily meal plan (breakfast, lunch, dinner, snacks). |
| `GET`  | `/api/v1/health` | Health check for the API. |
| `GET`  | `/api/v1/model-performance` | Retrieve ROC-AUC, F1, and Precision scores for the trained models. |

---

## 🛡️ License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
