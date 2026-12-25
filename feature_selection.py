import pandas as pd

#Load dataset
df = pd.read_csv("C:\\Users\\Shreyanki\\OneDrive\\Desktop\\student performance prediction\\datasets\\student-mat.csv", sep=",")

#Select important feature
X = df[["age","studytime","failures",
        "absences","G1","G2"]]

#Select target variable
y = df["G3"]

#Display features and target
print("Selected Features:")
print(X.head())

print("\nTarget Variable:")
print(y.head())

print("\nFeatures Shape:")
print(X.shape)

print("\nTarget Shape:")
print(y.shape)

print("\nFearture Names:")
print(X.columns.tolist())
