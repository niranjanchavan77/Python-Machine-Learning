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

    n = len(X) # 5

    numerator = 0
    denomerator = 0

    # calculate slope -> m
    for i in range(n):
        numerator = numerator +((X[i]-mean_x) * (Y[i]-mean_y))
        denomerator = denomerator + ((X[i]-mean_x) ** 2)

    m = numerator / denomerator

    print("slope of line ie m :",m)

    # y = mx+c
    # c = y - mx
    # c = ymean - m * xmean

    c = mean_y -( m * mean_x)
    print("Y intercept ie c : ",c)

    

    
def main():

    MarvellousPredictor()

if __name__ == "__main__":
    main()