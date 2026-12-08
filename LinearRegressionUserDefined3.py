import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def MarvellousPredictor():
    # load the data

    X = [1,2,3,4,5]
    Y = [3,4,2,4,5]

    print("values of independent variables X : ",X)
    print("values of dependent variables Y : ",Y)
    
    mean_x = np.mean(X)
    mean_y = np.mean(Y)

    print("mean_x is : ",mean_x)
    print("mean_y is : ",mean_y)

    


def main():

    MarvellousPredictor()

if __name__ == "__main__":
    main()