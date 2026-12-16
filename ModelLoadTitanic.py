import pandas as pd
import joblib

def LoadModel(filename):
    model = joblib.load(filename)

    print("model loaded successfully")

    print(model.feature_names_in_)

    return model

def PredictPassenger(model):
    print("enter the info : ")

    Pclass= int(input("enter the pclass (1/2/3)"))
    Sex=    int(input("enter the Sex (0 - M /1 - F)"))
    Age=    float(input("enter the Age : "))
    sibsp=  int(input("enter the sibsp : "))
    Parch=  int(input("enter the Parch : "))
    Fare=   int(input("enter the Fare : "))
    Embarked=float(input("enter the Embarked  : (0/1/2)"))

    passenger = pd.DataFrame([{
        "Pclass" : Pclass,
        "Sex": Sex,
        "Age": Age,
        "sibsp": sibsp,
        "Parch": Parch,
        "Fare": Fare,
        "Emarked_1.0": 1 if Embarked == 1 else 0,
        "Emarked_2.0": 2 if Embarked == 2 else 0,

    }])

    passenger = passenger[model.feature_names_in_]

    result = model.predict(passenger)
    print(result)

def main():
    model = LoadModel("MarvellousTitanic.pkl")

    PredictPassenger(model)
if __name__ == "__main__":
    main()
