import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#Load dataset
df = pd.read_csv("C:\\Users\\Shreyanki\\OneDrive\\Desktop\\student performance prediction\\datasets\\student-mat.csv", sep=",")

#Set graph style
sns.set_style("whitegrid")

#Graph 1:Diatribution of final grades
plt.figure(figsize=(8,5))
sns.histplot(df["G3"], bins=15 , kde=True)
plt.title("Distribution of Student Final Grades")
plt.xlabel("Final Grade (G3)")
plt.ylabel("Number of Students")
plt.show()

#Graph 2: Previous grade vs Final Grade
plt.figure(figsize=(8,5))
sns.scatterplot(x="G1", y="G3", data=df)
plt.title("First Period Grade vs Final Grade")
plt.xlabel("G1 Grade")
plt.ylabel("G3 Grade")
plt.show()

#Graph 3: Study time vs Average Final Grade
plt.figure(figsize=(8,5))
sns.barplot(x="studytime", y="G3", data=df)
plt.title("Study Tine vs Average Final Grade")
plt.xlabel("Study Time")
plt.ylabel("Average Final Grade")
plt.show()