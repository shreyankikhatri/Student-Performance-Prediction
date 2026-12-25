import numpy as np
import pandas as pd

#Load dataset
df = pd.read_csv("C:\\Users\\Shreyanki\\OneDrive\\Desktop\\student performance prediction\\datasets\\student-mat.csv", sep=",")

#Select features
X = df[["age","studytime","failures",
        "absences","G1","G2"]]

#Select target
y = df["G3"]

#Split dataset: 20% test, 80% train
#(same rows as sklearn's train_test_split with random_state=42)
order = np.random.RandomState(42).permutation(len(df))
n_test = int(np.ceil(len(df) * 0.2))
test_rows, train_rows = order[:n_test], order[n_test:]
X_train, X_test = X.iloc[train_rows], X.iloc[test_rows]
y_train, y_test = y.iloc[train_rows], y.iloc[test_rows]

#Display shapes 
print("Training Features:", X_train.shape)
print("Testing Feartures:", X_test.shape)

print("Training Features:", y_train.shape)
print("Testing Feartures:", y_test.shape)