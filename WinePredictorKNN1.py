import pandas as pd
import matplotlib.pyplot as plt

from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.preprocessing import StandardScaler

def MarvellousClassifier(DataPath):
     Border = "*="*44

     print(Border)
     print("step 1 : load the dataset from csv file")
     print(Border)

     df =pd. read_csv(DataPath)

     print(Border)
     print("some entries from dataset : ")
     print(df.head())
     print(Border)

def main():
    MarvellousClassifier("winePredictor.csv")

if __name__ =="__main__":
    main()