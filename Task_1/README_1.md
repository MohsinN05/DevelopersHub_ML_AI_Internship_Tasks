# 🌸 Task 1: Exploring and Visualizing the Iris Dataset

## 📌 Objective
The objective of this task was to load, inspect, and visualize a simple dataset in order to understand data distributions, relationships between features, and overall structure using Python.

---

## 📂 Dataset Used
**Iris Dataset (UCI Classification Dataset)**

- 150 samples
- 4 numerical features:
  - Sepal Length
  - Sepal Width
  - Petal Length
  - Petal Width
- Target variable:
  - Species (Setosa, Versicolor, Virginica)

The dataset was loaded using `pandas` (via seaborn).

---

## 🛠 Steps Performed

### 1️⃣ Data Loading & Inspection
- Loaded dataset using `pandas`
- Checked dataset shape using `.shape`
- Displayed first few rows using `.head()`
- Examined structure using `.info()`
- Generated summary statistics using `.describe()`

### 2️⃣ Data Visualization
Using `matplotlib` and `seaborn`:

- Scatter plots to analyze relationships between features
- Histograms to observe value distributions
- Box plots to identify potential outliers

---

## 📊 Key Findings

- Petal length and petal width clearly separate the species.
- Sepal width shows more overlap across species.
- The dataset contains no missing values.
- Very few significant outliers were detected.

---

## 🎯 Skills Demonstrated
- Data loading using pandas
- Exploratory Data Analysis (EDA)
- Descriptive statistics
- Data visualization using seaborn & matplotlib