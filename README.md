# linear_regression_e-commerce
A linear regression model to predict yearly customer spending using e-commerce behavioral data (scikit learn)
# 🛒 Linear Regression on E-Commerce Data
A machine learning project that uses *Linear Regression* to predict *Yearly Customer Spending* based on their e-commerce behavioral data. This project is built using *Python* and *scikit-learn*.

# 📌 Project Overview
The goal of this project is to:
- Analyze customer behavior data from an e-commerce platform.
- Build and train a Linear Regression model to predict yearly spending.
- Evaluate model performance using *R² score* and *Mean Absolute Error*.
- Visualize relationships between features and spending.

# 📂 Dataset
The dataset used is *Ecommerce Customers.csv*, which contains:
- Avg. Session Length (average session time)
- Time on App (minutes spent on mobile app)
- Time on Website (minutes spent on website)
- Length of Membership (years as a customer)
- Yearly Amount Spent (target variable)

# ⚙ Tech Stack
- *Python 3*
- *Pandas, NumPy* (data processing)
- *Matplotlib* (visualization)
- *scikit-learn* (machine learning)

# 🚀 Steps in the Project
1. *Data Loading & Exploration*
   - Checked for null values and data distribution.
   - Visualized relationships using pairplots and heatmaps.
2. *Feature Selection*
   - Selected key features for prediction.
3. *Model Training*
   - Split data into Train/Test sets.
   - Trained Linear Regression using scikit-learn.
4. *Model Evaluation*
   - Calculated R², MAE, MSE.
5. *Prediction*
   - Predicted yearly spending for new customer data.

# 📊 Visualization Example
Scatter plot showing *Actual vs Predicted Spending*:

```python
plt.scatter(y_test, predictions)
plt.xlabel("Actual Spending")
plt.ylabel("Predicted Spending")
plt.title("Actual vs Predicted Spending")
plt.show()
