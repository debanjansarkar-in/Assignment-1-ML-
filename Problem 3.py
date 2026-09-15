import pandas as pd

# Create the DataFrame
data = {
    "Student Name": ["Rahul", "Priya", "Amit", "Sneha", "Riya"],
    "Roll Number": [101, 102, 103, 104, 105],
    "Marks": [95, 85, 72, 68, 90],
    "Attendance": [90, 85, 95, 80, 92]
}

df = pd.DataFrame(data)

# Function to calculate grade
def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    else:
        return "F"

# Add the dynamically calculated Grade column
df["Grade"] = df["Marks"].apply(calculate_grade)

# Display the DataFrame
print(df)

