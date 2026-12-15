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


#------------------------------------------------------------------
#   Function name :   main()
#   Description :     entry point function
#   Input :           non
#   Output :          non
#   Author :          Niranjan Jagdish Chavan
#   Date :            16/08/2026
#------------------------------------------------------------------
def main():
    LoadData("MarvellousTitanicDataset.csv")

if __name__ == "__main__":
    main()