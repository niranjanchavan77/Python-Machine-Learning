import pandas as pd
import matplotlib.pyplot as plt

from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.preprocessing import StandardScaler

def MarvellousClassifier(DataPath):
    Border = "*="*45

    print(Border)
    print("step 1 : load the dataset from csv file")
    print(Border)

    df =pd. read_csv(DataPath)

    print(Border)
    print("some entries from dataset : ")
    print(df.head())
    print(Border)


    print(Border)
    print("step 2 : Clean the dataset")
    print(Border)

    df.dropna(inplace= True)

    print("shape of dataset : ",df.shape)
    
    print("total records : ",df.shape[0])
    print("total columns : ",df.shape[1])

    print(Border)

    print(Border)
    print("step 3 : seperate independent and dependent variable")
    print(Border)

    X = df.drop(columns=['Class'])
    Y = df['Class']

    print("shape of X : ",X.shape)
    print("shape of Y : ",Y.shape)

    print(Border)
    print("input columns : ",X.columns.tolist())
    print("output columns : Class")
    print(Border)


def main():
    MarvellousClassifier("winePredictor.csv")

if __name__ =="__main__":
    main()