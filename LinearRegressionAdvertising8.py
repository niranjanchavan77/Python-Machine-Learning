import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error,r2_score

def MarvellousRegression(DataPath):
    Border = "*="*40
    
    #step 1 : load the data
    print(Border)
    print("load the data")
    print(Border)

    df = pd.read_csv("Advertising.csv")

    print(df.head())

    #step 2 : remove unwanted columns
    print(Border)
    print("remove unwanted columns")
    print(Border)

    if "Unnamed: 0" in df.columns:
        df = df.drop(columns=["Unnamed: 0"])

    print(df.head())

    #step 3 : check missing valuye
    print(Border)
    print("check missing values")
    print(Border)

    print("total missing values : ")

    print(Border)
    print(df.isnull().sum())
    print(Border)

    #step 4 : statistical summary
    print(Border)
    print("statistical summary")
    print(Border)

    print(df.describe())

    #step 5 : correlation
    print(Border)
    print("correlation")
    print(Border)

    print(df.corr())

    #step 6 : separate independent and dependent variables
    print(Border)
    print("separate independent and dependent variables")
    print(Border)
    
    X = df[["TV","radio","newspaper"]]
    Y = df["sales"]

    print("independent variables : ")
    print(X.head())

    print("dependet variable : ")
    print(Y.head())

    #step 7 : split dataset
    print(Border)
    print("split dataset")
    print(Border)

    X_train, X_test, Y_train, Y_test = train_test_split(
        X,
        Y,
        test_size=0.2,
        random_state=42
    )

    print("training data : ",X_train.shape)
    print("testing data : ",X_test.shape)

    #step 8 : create and train the mode
    print(Border)
    print("create and train the model")
    print(Border)

    model = LinearRegression()

    model = model.fit(X_train,Y_train)

    print("model trained successfully")

    #step 9 : test the mode
    print(Border)
    print("test the model")
    print(Border)

    Y_pred = model.predict(X_test)

    print("Expected answers : ")
    print(Y_test[:3])

    print("pedeicted ans :")
    print(Y_pred[:3])

    #step 10 : evaluate the model
    print(Border)
    print("evaluate the model")
    print(Border)

    MSE = mean_squared_error(Y_test,Y_pred)

    RMSE = np.sqrt(MSE)

    R2 = r2_score(Y_test,Y_pred)

    print("msc : ",MSE)
    print("RMSE : ",RMSE)
    print("R2 : ",R2)

    #step 11 : display coefficient 
    print(Border)
    print("display coefficient")
    print(Border)

    print("TV coefficient : ",model.coef_[0])
    print("Radio coefficient : ",model.coef_[1])
    print("Newspaper coefficient : ",model.coef_[2])

    print("intercept : ",model.intercept_)

def main():
    MarvellousRegression("Advertising.csv")
    

if __name__ == "__main__":
    main()