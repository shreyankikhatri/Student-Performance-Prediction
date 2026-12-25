import pandas as pd

# Load the dataset
df = pd.read_csv("C:\\Users\\Shreyanki\\OneDrive\\Desktop\\student performance prediction\\datasets\\student-mat.csv", sep=",")

# Display dataset in proper table format
print("FIRST 5 ROWS:")
print(df.head().to_string())

print("\nDATASET SHAPE:")
print(df.shape)

print("\nCOLUMN NAMES:")
print(df.columns.tolist())

print("\nDataset Information:")
df.info()

print("\nStatistical Information:")
print(df.describe())    

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate records:")
print(df.duplicated().sum())

print("\nAverage Marks:")
print(df["G3"].mean())

print("\nHighest Final Grade:")
print(df["G3"].max())

print("\nLowest Final Grade:")
print(df["G3"].min())

print("\nGender Distribution:")
print(df["sex"].value_counts())