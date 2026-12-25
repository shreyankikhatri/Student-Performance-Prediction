import pandas as pd

data = {
    "Name": ["Rahul","Priya","Amit","Neha"],
    "Study_hours": [2,5,3,6],
    "Attendance": [60,85,70,95],
    "Marks": [45,80,55,90]

}

df = pd.DataFrame(data)
print(df)

print(df.head())
print(df.tail())
print(df.shape)
print(df.columns)
print(df.info())
print(df.describe())
print(df.isnull().sum())
print(df["Marks"].mean())
print(df[df["Marks"] > 60])
print(df.sort_values(by="Marks", ascending=False))


import pandas as pd

df = pd.read_csv("student_data.csv")
print(df.head())