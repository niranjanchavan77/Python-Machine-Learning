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

    print(Border)
    print("step 4 : split the dataset for testing and training")
    print(Border)

    X_train , X_test, Y_train , Y_test = train_test_split(X,Y,test_size=0.5,random_state=42,stratify=Y)

    print(Border)
    print("Details of training and testing data")

    print("shape of X_train : ",X_train.shape)
    print("shape of X_test : ",X_test.shape)
    print("shape of Y_train : ",Y_train.shape)
    print("shape of Y_test : ",Y_test.shape)

    print(Border)

    print(Border)
    print("step 5 : feture scaling")
    print(Border)

    scalar = StandardScaler()
    X_train_scaled = scalar.fit_transform(X_train)
    X_test_scaled = scalar.fit_transform(X_test)

    print("feture scaling done")
    print(Border)

    print(Border)
    print("step 6 : hyperparameter tuning")
    print(Border)

    accuracy_scores = []
    k_value = range(1,21)

    for k in k_value:
        model = KNeighborsClassifier(n_neighbors = k)
        model = model.fit(X_train_scaled,Y_train)
        Y_pred = model.predict(X_test_scaled)
        accuracy = accuracy_score(Y_test,Y_pred)
        accuracy_scores.append(accuracy)

    print("accuracy report : ")

    for no in accuracy_scores:
        print(no)

    print(Border)

    print(Border)
    print("graphical representation ")
    print(Border)

    plt.figure(figsize=(8,5))
    plt.plot(k_value,accuracy_scores,marker= "o")

    plt.title("k values vs accuracy")
    plt.xlabel("value of k")
    plt.ylabel("accuracy")
    plt.grid(True)
    plt.xticks(list(k_value))
    
    plt.show()

def main():
    MarvellousClassifier("winePredictor.csv")

if __name__ =="__main__":
    main()