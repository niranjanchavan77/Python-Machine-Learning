import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score , confusion_matrix

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier

from sklearn.ensemble import VotingClassifier

#--------------------------------------------------

# step 1 : load the dataset

df = pd.read_csv("breast_cancer.csv")

print("shape of data set : ",df.shape)

print("first few data : ")
print(df.head())

# step 2 : seperate features and labels 

X = df.drop("target",axis=1)
Y = df["target"]

print("X shape : ",X.shape)
print("X shape : ",Y.shape)

# step 3 : split dataset for training and testing

X_train , X_test , Y_train , Y_test = train_test_split(
                                                        X,
                                                        Y,
                                                        test_size=0.2 , 
                                                        random_state=42
                                                        )

# step 4 : scale the features 

scalar = StandardScaler()

X_train = scalar.fit_transform(X_train)
X_test = scalar.fit_transform(X_test)

# step 5.1 : creat the individual models

model_log = LogisticRegression(max_iter=1000)

model_det = DecisionTreeClassifier(random_state = 42)

model_knn = KNeighborsClassifier(n_neighbors = 5)

# step 5.2 : create the voteing model

model = VotingClassifier(
    estimators = [
        ('logistic',model_log),
        ('decision_tree',model_det),
        ('Knn',model_knn)
    ],

    voting = 'soft'
)

# step 6 : train the model

model = model.fit(X_train,Y_train)

# step 7 : test the model 

Y_pred = model.predict(X_test)

# step 8 : Evaluate the model

print("accuracy : ",accuracy_score(Y_test,Y_pred))

print("confusion matrix : ")
print(confusion_matrix(Y_test,Y_pred))
