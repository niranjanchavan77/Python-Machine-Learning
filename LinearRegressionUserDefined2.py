import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def MarvellousPredictor():
    # load the data

    X = [1,2,3,4,5]
    Y = [3,4,2,4,5]

    print("values of independent variables X : ",X)
    print("values of dependent variables Y : ",Y)

    sum_x = 0
    sum_y = 0

    for i in range(len(X)):
        sum_x = sum_x + X[i]
        sum_y = sum_y + Y[i]

    mean_x = sum_x / len(X)
    mean_y = sum_y / len(Y)

    print("mean_x is : ",mean_x)
    print("mean_y is : ",mean_y)




def main():

    MarvellousPredictor()

if __name__ == "__main__":
    main()