import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import BaggingRegressor
from sklearn.metrics import mean_squared_error , r2_score

#---------------------------------------------------------

# step 1 : load the data 

df = pd.read_csv("california_housing.csv")

print("shape of data : ",df.shape)
print("first few data : ",df.head())

# step 2 : separate features and labels

X = df.drop("target" , axis = 1)
Y = df["target"]

print("shape of x : ",X.shape)
print("shape of y : ",Y.shape)

# step 3 : split dataset for training and testing 

X_train , X_test , Y_train , Y_test = train_test_split(X,Y,test_size=0.2,random_state=42)

# step 4.1 : create the model 

base_model = DecisionTreeRegressor(random_state= 42)

# step 4.2 : create the bagging model

model = BaggingRegressor(
    estimator= base_model,
    n_estimators=10,
    random_state=42
)

# step 5 : train the model

model = model.fit(X_train,Y_train)
 
# step 6 : test the model

Y_pred = model.predict(X_test)

# step 7 : evaluate the model

print("MSE : ",mean_squared_error(Y_test,Y_pred))
print("R2 : ",r2_score(Y_test,Y_pred))
