import streamlit as st
import pandas as pd

# Load dataset
df = pd.read_csv("jobs.csv")

# Clean data
df = df.drop(columns=['Unnamed: 0'], errors='ignore')
df = df.dropna()

# Salary cleaning
df['Salary Estimate'] = df['Salary Estimate'].str.replace('[^0-9-]', '', regex=True)
salary_split = df['Salary Estimate'].str.split('-', expand=True)

df['Min Salary'] = pd.to_numeric(salary_split[0], errors='coerce')
df['Max Salary'] = pd.to_numeric(salary_split[1], errors='coerce')
df['Avg Salary'] = (df['Min Salary'] + df['Max Salary']) / 2

# Skills analysis
skills_list = ['Python', 'SQL', 'Excel', 'Machine Learning', 'Java', 'Power BI']
skills_count = {}

for skill in skills_list:
    skills_count[skill] = df['Job Description'].str.contains(skill, case=False, na=False).sum()

# -------------------------------
# UI STARTS HERE 🔥
# -------------------------------

st.title("📊 Job Market Trend Analyzer")

# Show dataset
if st.checkbox("Show Dataset"):
    st.write(df.head())

# Top Job Roles
st.subheader("🔥 Top Job Roles")
st.bar_chart(df['Job Title'].value_counts().head(10))

# Top Locations
st.subheader("📍 Top Locations")
st.bar_chart(df['Location'].value_counts().head(10))

# Top Paying Jobs
st.subheader("💰 Top Paying Roles")
salary_data = df.groupby('Job Title')['Avg Salary'].mean().sort_values(ascending=False).head(10)
st.bar_chart(salary_data)

# Skills Demand 🔥
st.subheader("🧠 Most In-Demand Skills")
st.bar_chart(pd.Series(skills_count))

# Search Feature
role = st.text_input("🔍 Search Job Role")

if role:
    filtered = df[df['Job Title'].str.contains(role, case=False, na=False)]
    st.write(filtered)

# Location Filter
location = st.selectbox("📍 Filter by Location", df['Location'].unique())

filtered_loc = df[df['Location'] == location]
st.write(filtered_loc)