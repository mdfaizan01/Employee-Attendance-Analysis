
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Employee Attendance Analysis",
    page_icon="📊",
    layout="wide"
)

# Dashboard title
st.title("📊 Employee Attendance Analysis Dashboard")
st.write("Analyze employee attendance and working hours.")

# Read Excel dataset
file_path = Path("Data/attendance.xlsx")

if not file_path.exists():
    st.error("Dataset not found! Check Data/attendance.xlsx")
    st.stop()

df = pd.read_excel(file_path)

# Check required columns
required_columns = [
    "Employee_ID", "Department",
    "Status", "Working_Hours"
]

if not all(col in df.columns for col in required_columns):
    st.error("Your Excel file is missing required columns.")
    st.stop()

# Sidebar filters
st.sidebar.header("Filters")

departments = ["All"] + sorted(
    df["Department"].dropna().unique().tolist()
)

selected_department = st.sidebar.selectbox(
    "Select Department", departments
)

filtered_df = df.copy()

if selected_department != "All":
    filtered_df = filtered_df[
        filtered_df["Department"] == selected_department
    ]

# KPI calculations
total_employees = filtered_df["Employee_ID"].nunique()
present = (filtered_df["Status"] == "Present").sum()
late = (filtered_df["Status"] == "Late").sum()
absent = (filtered_df["Status"] == "Absent").sum()

avg_hours = filtered_df["Working_Hours"].mean()

# KPI cards
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Employees", total_employees)
col2.metric("Present Records", present)
col3.metric("Late Records", late)
col4.metric("Absent Records", absent)

st.divider()

# Attendance chart
st.subheader("Attendance Status")

attendance = filtered_df["Status"].value_counts()

chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.write("Attendance Count")
    st.bar_chart(attendance)

with chart_col2:
    st.write("Attendance Percentage")
    fig, ax = plt.subplots()
    attendance.plot(
        kind="pie",
        autopct="%1.1f%%",
        ax=ax
    )
    ax.set_ylabel("")
    st.pyplot(fig)
    plt.close(fig)

# Department analysis
st.subheader("Department-wise Attendance")

dept = filtered_df.groupby("Department")["Status"].count()

st.bar_chart(dept)

# Average working hours
st.subheader("Average Working Hours")
st.metric(
    "Average Working Hours",
    f"{avg_hours:.2f}" if pd.notna(avg_hours) else "N/A"
)

# Dataset preview
st.subheader("Attendance Dataset")
st.dataframe(filtered_df, use_container_width=True)

# Missing values
with st.expander("Check Missing Values"):
    st.write(filtered_df.isnull().sum())

# Download filtered data
st.download_button(
    "Download Attendance Data",
    data=filtered_df.to_csv(index=False),
    file_name="attendance_data.csv",
    mime="text/csv"
)

st.success("Attendance analysis completed successfully!")
