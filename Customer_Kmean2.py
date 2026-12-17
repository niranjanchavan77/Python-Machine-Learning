import pandas as pd
import matplotlib.pyplot as plt

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

def main():
    # step 1 : load the data

    df = pd.read_csv("Mall_Customers.csv")

    print("dataset loaded with values : ")
    print(df.head())

    print("missing values : ")
    print(df.isnull().sum())

    # step 2 : features selection

    X = df[["AnnualIncome","SpendingScore"]]

    print("selected features : ")
    print(X.head())


if __name__=="__main__":
    main()