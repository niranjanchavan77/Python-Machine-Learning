import numpy as np
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import accuracy_score, confusion_matrix

# step 1 : Load Data

#------------------------------------------------------------------
#   Function name :   LoadData
#   Description :     Load the data from csv
#   Input :           Name of csv file
#   Output :          DataFrame 
#   Author :          Niranjan Jagdish Chavan
#   Date :
#------------------------------------------------------------------

def LoadData(filename):
    df = pd.read_csv(filename)

    print("dataset loaded successfully")
    print(df.head())

    return df

# step 2 : data preprocessing

#------------------------------------------------------------------
#   Function name :   PreprocessData
#   Description :     performs data analysis
#   Input :           data frame
#   Output :          updated data frame
#   Author :          Niranjan Jagdish Chavan
#   Date :            16/08/2026
#------------------------------------------------------------------

def PreprocessData(df):
    df = df.drop([
        "Passengerid",
        "zero",
        "name"
    ],
    errors = "ignore"
    )

    # handle missing values
    df["Age"] = df["Age"].fillna(df["Age"].median())
    df["Fare"] = df["Fare"].fillna(df["Fare"].median())
    df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])

    # convert categorical to numeric data
    df = pd.get_dummies(
        df,
        columns=["Embarked"],
        drop_first= True,
        dtype=int
    )
    
    print(df.head())

    print("data preprocessing completed")

    return df

# step 3 : Splitdata

#------------------------------------------------------------------
#   Function name :   Splitdata
#   Description :     it performs splitting activity
#   Input :           Data frame
#   Output :          4 subset for train8ing testing
#   Author :          Niranjan Jagdish Chavan
#   Date :
#------------------------------------------------------------------

def SplitData(df):
    X = df.drop("Survived", axis = 1)
    Y = df["Survived"]

    X_train, X_test , Y_train, Y_test = train_test_split(
        X,
        Y,
        test_size=0.2,
        random_state=42
    )

    print("dataset splitting completed successfully")
    return X_train, X_test , Y_train , Y_test

#------------------------------------------------------------------
#   Function name :   main()
#   Description :     entry point function
#   Input :           non
#   Output :          non
#   Author :          Niranjan Jagdish Chavan
#   Date :            16/08/2026
#------------------------------------------------------------------
def main():
    # step 1
    df = LoadData("MarvellousTitanicDataset.csv")

    # step 2
    df = PreprocessData(df)

    # step 3
    X_train, X_test , Y_train , Y_test = SplitData(df)

if __name__ == "__main__":
    main()