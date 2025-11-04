# 🚗 Vehicle Segmentation & Customer Prediction

**Data Mining & Machine Learning Project**

---

## 📘 Project Overview

This academic project focuses on analyzing vehicle and customer data to create a predictive system that suggests the most suitable vehicle category for each client.

The approach combines **data preprocessing, clustering, supervised learning**, and **visualization** — providing both analytical insight and a practical prediction interface.

---

## 🔍 Project Workflow

### 1. Data Cleaning & Preparation

Data was first cleaned and unified using **Power BI**, where multiple Excel sources were merged:

* Vehicle catalogue (technical features)
* Registration dataset
* Customer dataset

Power BI was used to:

* Remove irrelevant or redundant variables (e.g., price, color, number of doors)
* Join tables via `RELATED` relationships
* Enrich each record with demographic attributes (age, family situation, number of children, etc.)

The resulting dataset was exported as clean Excel files for model training.

---

### 2. Unsupervised Clustering

**Goal:** Identify homogeneous groups of vehicles based on their characteristics.

* Algorithm: **K-Means**
* Variables used: `puissance (engine power)` and `longueur (length)`
* Methods: **Elbow** and **Silhouette** to determine optimal `k`

📊 **Result:** 3 interpretable segments

| Cluster | Description                | Label               |
| ------- | -------------------------- | ------------------- |
| Low     | Small cars, low power      | *Urban Compact*     |
| Medium  | Mid-size cars              | *Family Spacious*   |
| High    | Powerful and long vehicles | *High-End Powerful* |

---

### 3. Supervised Classification

**Goal:** Predict the vehicle category that best fits a customer profile.

* Algorithm: **Random Forest Classifier**
* Features: `Taux`, `NbEnfants`, `SituationFamiliale`, `DeuxiemeVoiture`
* Evaluation: Accuracy, Recall, F1-score, Confusion Matrix

The model was trained and tuned on the merged dataset, then saved for reuse (`meilleur_modele_random_forest.pkl`).

---

### 4. Model Deployment (Tkinter Interface)

A lightweight local **Tkinter** application allows real-time category prediction:

* User inputs demographic and personal data
* The trained Random Forest model predicts the best vehicle segment
* Results are displayed instantly in a friendly UI

---

## 🧰 Tech Stack

| Category         | Tools & Libraries                  |
| ---------------- | ---------------------------------- |
| Language         | Python                             |
| Data Analysis    | Pandas, NumPy                      |
| Machine Learning | Scikit-Learn, RandomForest, KMeans |
| Visualization    | Seaborn, Matplotlib                |
| Data Cleaning    | Power BI, Excel                    |
| GUI              | Tkinter                            |
| Export           | Joblib, OpenPyXL                   |

---

## 📈 Results Summary

* 3 **well-separated vehicle clusters** identified with interpretable meanings
* **Clean, unified dataset** prepared via Power BI integration
* **Random Forest model** with strong accuracy and stability
* **Interactive GUI app** enabling offline predictions

---

## 📂 Repository Structure

```
├── clustering.py                     # K-Means segmentation of vehicles
├── EntrainementModelClassification.ipynb  # Training & evaluation of Random Forest
├── TestPerformances.py               # Comparison of multiple models and parameters
├── MiseEnOeuvreClassification.py     # Application of trained model to marketing data
├── interface_prediction.py           # Tkinter GUI for real-time predictions
├── data/                             # Clean Excel datasets (optional)
└── README.md                         # Project documentation
```

---

## 🚀 Future Improvements

* Add dashboard visualization in Power BI or Streamlit
* Integrate SHAP or feature importance analysis for model explainability
* Deploy web version of the prediction interface

---

## 👨‍💻 Author

**Abdelhamid LOUZALI**
Master’s Student – Data Science & Intelligent Industry
📍 ENSAM Meknès, Morocco

---


