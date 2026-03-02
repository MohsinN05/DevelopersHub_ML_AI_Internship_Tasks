# 📈 Task 2: Predicting Future Stock Prices (Short-Term)

## 📌 Objective
To predict the next day’s closing stock price using historical market data and compare the performance of Linear Regression and Random Forest models.

---

## 📂 Dataset Used
Stock market data retrieved from Yahoo Finance using the `yfinance` Python library.

Selected stock: Microsoft

Features used:
- Open
- High
- Low
- Volume

Target:
- Next day's Close price

---

## 🛠 Methodology

### 1️⃣ Data Collection
- Retrieved historical stock data using `yfinance`.
- Created a shifted target column for next-day closing price.
- Split data into training and testing sets.

### 2️⃣ Models Applied

#### 🔹 Linear Regression
- Assumes linear relationship between features and target.
- Simple and interpretable.
- Used as a baseline model.

#### 🔹 Random Forest Regressor
- Ensemble learning model.
- Captures non-linear relationships.
- More complex and flexible.

---

## 📊 Model Comparison

| Aspect | Linear Regression | Random Forest |
|--------|------------------|---------------|
| Handles Non-Linearity | ❌ No | ✅ Yes |
| Model Complexity | Low | High |
| Interpretability | High | Medium |
| Performance (This Task) | ✅ Better | Slightly Lower |

---

## 📈 Evaluation Results

- Linear Regression achieved better prediction accuracy compared to Random Forest.
- The actual vs predicted plot showed stronger alignment with Linear Regression.
- The stock data in this case exhibited relatively linear short-term behavior, favoring a linear model.
- Random Forest showed slightly higher variance and minor overfitting.

---

## 🔎 Key Insights

- Simpler models can outperform complex models when data follows a near-linear trend.
- Model selection should be based on empirical performance, not complexity alone.
- Linear Regression provided stable and reliable predictions for short-term forecasting.

---

## 🎯 Skills Demonstrated
- Time series data handling
- API-based data retrieval (yfinance)
- Regression modeling
- Model comparison and evaluation
- Visualization of predictions