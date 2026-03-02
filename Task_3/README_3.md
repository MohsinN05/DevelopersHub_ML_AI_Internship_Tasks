# ❤️ Task 3: Heart Disease Prediction

## 📌 Objective
To build and compare classification models that predict whether a patient is at risk of heart disease using clinical health indicators.

---

## 📂 Dataset Used
Heart Disease UCI Dataset 
Link: https://www.kaggle.com/datasets/ketangangal/heart-disease-dataset-uci

Features include:
- Age
- Sex
- Chest Pain Type
- Resting Blood Pressure
- Cholesterol
- Fasting Blood Sugar
- Rest ECG
- Maximum Heart Rate
- Exercise-Induced Angina
- Oldpeak (ST depression)
- Slope
- Number of Vessels Colored by Fluoroscopy
- Thalassemia

Target:
- 0 → No Heart Disease
- 1 → Heart Disease

---

## 🛠 Data Preprocessing

- Cleaned dataset and handled missing values.
- Converted categorical variables using encoding.
- Converted vessels column to numeric format.
- Applied median imputation for missing values.
- Standardized numerical features using `StandardScaler`.
- Performed stratified train-test split.

---

## 🧠 Models Applied

### 🔹 Logistic Regression
- Linear classification model.
- Produces probability-based predictions.
- Lower risk of overfitting.
- Highly interpretable via coefficients.

### 🔹 Decision Tree Classifier
- Rule-based model.
- Captures non-linear patterns.
- Depth controlled to reduce overfitting.

---

## 📊 Model Evaluation

Metrics used:
- Accuracy
- ROC-AUC Score
- Confusion Matrix
- Precision & Recall

### Model Comparison

| Metric | Logistic Regression | Decision Tree |
|--------|--------------------|---------------|
| Accuracy | ✅ Higher | Slightly Lower |
| ROC-AUC | ✅ Better | Moderate |
| Overfitting Risk | Low | Higher |
| Interpretability | Coefficients | Decision Rules |

---

## 📈 Visualizations Included

- Target distribution plot
- Feature histograms
- Correlation heatmap
- Confusion matrices
- ROC curve comparison
- Feature importance analysis

---

## 🔎 Key Findings

- Logistic Regression outperformed Decision Tree in both accuracy and ROC-AUC.
- The dataset showed strong linear separability between classes.
- Logistic Regression generalized better to unseen data.
- Important predictive features included:
  - Oldpeak (ST depression)
  - Number of vessels colored
  - Thalassemia
  - Maximum heart rate

- In medical prediction tasks, minimizing false negatives is critical. Logistic Regression showed better sensitivity.

---

## 🎯 Skills Demonstrated
- Binary classification
- Medical data interpretation
- ROC-AUC evaluation
- Confusion matrix analysis
- Feature importance extraction
- Model comparison