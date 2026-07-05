# Model and Pipeline Architecture

## 1. The Machine Learning Models
**What we are using:**

* **Scikit-Learn `RandomForestClassifier`**
* We train two separate Random Forest models per disease:
  * A **Binary Classifier** (predicts whether the user has the disease: 0 or 1)
  * A **Severity Classifier** (predicts the severity tier: Healthy, Mild, Moderate, Severe)

**Why we chose Random Forest:**

* **Explainability & Feature Importance:** In healthcare, it is critical to know why a model made a prediction. Random Forest allows us to easily extract feature importance (e.g., knowing that BMI or Fasting Blood Sugar was the main driver for a diabetes prediction).
* **Robustness to Tabular Data:** Medical data is highly tabular, containing a mix of continuous (blood pressure) and categorical (smoking status) variables. Tree-based models like Random Forest handle mixed data types natively and capture non-linear relationships much better than linear models.
* **Resilience to Overfitting:** By ensembling multiple decision trees (bagging), it prevents the model from memorizing the training data, which is crucial when dealing with noisy medical datasets.

**Why not anything else?**

* **Deep Learning / Neural Networks:** NNs are often "black boxes," making them hard to interpret in a clinical context. They also require massive amounts of data to outperform tree-based models on tabular data.
* **Logistic Regression:** While highly interpretable, it assumes linear relationships between features and the target. It often underfits complex medical interactions (e.g., the compounding risk of age combined with high blood pressure).
* **Gradient Boosting (XGBoost/LightGBM):** These are great alternatives and often yield slightly higher accuracy. However, Random Forest is much easier to tune, requires fewer hyperparameters, and is less prone to overfitting on smaller datasets right out of the box.

## 2. The Data & Training Pipeline
**What we are using:**

* **The Harmonizer Pattern:** We use a series of modular data harmonizers (`DiabetesHarmonizer`, `HeartHarmonizer`, `CKDHarmonizer`, etc.).
* **Data Preprocessing:** Standardized using `StandardScaler` for continuous variables and `LabelEncoder` for target labels.
* **Unified Engine (`MultiDiseaseRiskEngine`):** An orchestrator that vertically concatenates the harmonized data into a unified schema and loops through the diseases to train all the respective models.

**Why we chose this pipeline architecture:**

* **Modularity & Scalability:** Real-world medical data comes from disparate sources with different column names and formats. The Harmonizer pattern isolates the cleaning logic for each disease. If we want to add a new disease (e.g., Alzheimer's), we simply write an `AlzheimersHarmonizer` without touching the core engine.
* **Unified Schema:** By vertically concatenating the data into a single `unified_health.csv`, the frontend and API can rely on a consistent, predictable set of inputs (e.g., age, bmi, blood_pressure) regardless of which disease risk is being calculated.
* **StandardScaler over Min-Max:** We use standard scaling (Z-score normalization) because medical measurements often have physiological outliers that we don't want squished away. Standard scaling handles outliers better than Min-Max scaling.

**Why not an end-to-end multi-label classifier?**

* Instead of training one giant model to predict all diseases at once (Multi-label classification), we train independent models per disease.
* **Reasoning:** Medical causality is specific. The features that strongly predict CKD (Kidney Disease) might add unnecessary noise when predicting NAFLD (Liver Disease). Independent models ensure that the metrics and feature importances remain strictly localized to the pathophysiology of that specific disease.
