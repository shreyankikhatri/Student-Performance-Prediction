import numpy as np

marks = np.array([60,70,80,90,50])

print(marks)
print("Average Marks:", np.mean(marks))
print("Maximum Marks:", np.max(marks))
print("Minimum Marks:", np.min(marks))
print("Total Marks:", np.sum(marks))


marks = np.array([
    [70,80,90],
    [60,75,85],
    [90,95,88] 
])

print("Student Marks:")
print(marks)

print("Average marks:", np.mean(marks))
print(np.mean(marks, axis=1))  