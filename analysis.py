import pandas as pd
import matplotlib.pyplot as plt

# Read Dataset-

df = pd.read_excel("Data/attendance.xlsx")

# First 5 Rows

print("First 5 Rows:")
print(df.head())

# Check Missing Values

print("\nMissing Values:")
print(df.isnull().sum())

# Total Employees

print("\nTotal Employees:")
print(df["Employee_ID"].nunique())

# Attendance Count

attendance = df["Status"].value_counts()

print("\nAttendance Count:")
print(attendance)

# Department-wise Attendance

dept = df.groupby("Department")["Status"].count()

print("\nDepartment-wise Attendance:")
print(dept)

# Average Working Hours

print("\nAverage Working Hours:")
print(df["Working_Hours"].mean())

# Bar Chart

attendance.plot(kind="bar")
plt.title("Attendance Status")
plt.xlabel("Status")
plt.ylabel("Count")
plt.show()

# Pie Chart

attendance.plot(kind="pie", autopct="%1.1f%%")
plt.title("Attendance Percentage")
plt.ylabel("")
plt.show()

# Save Bar Chart

attendance.plot(kind="bar")
plt.title("Attendance Status")
plt.savefig("graphs/attendance_chart.png")