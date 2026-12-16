import numpy as np
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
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

# step 4 : training model
#------------------------------------------------------------------
#   Function name :   TrainModel
#   Description :     performs model training
#   Input :           Training features and labels
#   Output :          Trained model
#   Author :          Niranjan Jagdish Chavan
#   Date :            16/08/2026
#------------------------------------------------------------------

def TrainModel(X_train, Y_train):
    model = LogisticRegression(max_iter=1000)

    model = model.fit(X_train , Y_train)

    print("model trained succesfully")

    return model

# step 5
#------------------------------------------------------------------
#   Function name :   EvaluateModel()
#   Description :     perfoerms model testing
#   Input :           model, testing data(features , labels)
#   Output :          non
#   Author :          Niranjan Jagdish Chavan
#   Date :            16/08/2026
#------------------------------------------------------------------

def EvaluateModel(model, X_test , Y_test):
    Y_pred = model.predict(X_test)

    accuracy = accuracy_score(Y_test,Y_pred)

    print("Accuracy is : ",accuracy)

    print(confusion_matrix( Y_test , Y_pred ))

# step 6 : preserved
#------------------------------------------------------------------
#   Function name :   PreserveModel()
#   Description :     Perform model preservation into .pkl file
#   Input :           model
#   Output :          non
#   Author :          Niranjan Jagdish Chavan
#   Date :            16/08/2026
#------------------------------------------------------------------

def PreserveModel(model,filename):
    joblib.dump(model,filename)

    print("model preserved with name : ",filename)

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

    # step 4
    model = TrainModel(X_train , Y_train)

    # step 5
    EvaluateModel(model , X_test , Y_test)

    # step 6
    PreserveModel(model,"MarvellousTitanic.pkl")

if __name__ == "__main__":
    main()