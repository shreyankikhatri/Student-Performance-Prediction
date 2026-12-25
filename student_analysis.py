import pandas as pd
import numpy as np

data = {
    "Name": ["Rahul","Priya","Amit","Neha","Karan"],
    "Study_hours": [2,5,3,6,4],
    "Attendance": [60,85,70,95,80],
    "Marks": [45,80,55,90,70]
}

df = pd.DataFrame(data)

print("STUDENT DATA ANALYSIS")
print(df)

print("\nAverage Marks:")
print(np.mean(df["Marks"]))

print("Highest Marks:")
print(df["Marks"].max())

print("Lowest Marks:")
print(df["Marks"].min())

print("\nStudents with Marks greater than 60:")
print(df[df["Marks"] > 60])

print("\nAverage Attendance:")
print(df["Attendance"].mean())
