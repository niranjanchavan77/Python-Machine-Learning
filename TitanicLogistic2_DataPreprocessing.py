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

if __name__ == "__main__":
    main()