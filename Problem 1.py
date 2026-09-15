import numpy as np

marks = np.array([78, 65, 89, 72, 90, 55, 68, 84, 76, 95])

# Calculations
mean = np.mean(marks)       
median = np.median(marks)
std_dev = np.std(marks)
maximum = np.max(marks)
minimum = np.min(marks)

# Display results
print("Internal Marks:", marks)
print("Mean:", mean)
print("Median:", median)
print("Standard Deviation:", std_dev)
print("Maximum:", maximum)
print("Minimum:", minimum)
