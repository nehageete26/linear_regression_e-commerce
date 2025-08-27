# how much a customer is going to spent per year in $
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
df = pd.read_csv(r"C:\Users\HP\Downloads\Ecommerce Customers")
# print(df.columns)

X = df[['Avg. Session Length','Time on App','Time on Website','Length of Membership']]
y = df['Yearly Amount Spent']

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)

model = LinearRegression()
model.fit(X_train,y_train)

predict = model.predict(X_test)
full_X_predict = model.predict(X)

mse = mean_squared_error(y_test,predict)
print(f"mean sqaured error is: {mse}")
r2 = r2_score(y_test,predict)
print(f"r2 score is: {r2}")

new_customer = [[34.5,12.0,39.0,4.5]]
predicted_spent = model.predict(new_customer)
print(predicted_spent)

# visualise 
plt.figure(figsize=(8,6))
plt.scatter(y_test, predict, color='blue',edgecolors='black')
plt.plot([y_test.min(),y_test.max()],[y_test.min(),y_test.max()],'r',linewidth=2,)

plt.title("actual vs predicted values yearly amount spent",fontsize=14)
plt.xlabel("actual yearly amount spent in ($)",fontsize=12)
plt.ylabel("predicted yearly amount spent in ($)",fontsize=12)

plt.grid(True)
plt.show()
