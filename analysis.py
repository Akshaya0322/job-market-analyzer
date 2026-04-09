import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# STEP 1: Load Dataset
# -------------------------------
df = pd.read_csv("jobs.csv")

print("Columns in dataset:")
print(df.columns)

print("\nFirst 5 rows:")
print(df.head())

# -------------------------------
# STEP 2: Clean Data
# -------------------------------

# Remove unwanted column
df = df.drop(columns=['Unnamed: 0'], errors='ignore')

# Remove null values
df = df.dropna()

# Remove duplicates
df = df.drop_duplicates()

# -------------------------------
# STEP 3: Top Job Roles
# -------------------------------
print("\nTop Job Roles:")
print(df['Job Title'].value_counts().head(10))

# -------------------------------
# STEP 4: Top Locations
# -------------------------------
print("\nTop Locations:")
print(df['Location'].value_counts().head(10))

# -------------------------------
# STEP 5: Salary Analysis
# -------------------------------

# Clean salary text
df['Salary Estimate'] = df['Salary Estimate'].str.replace('[^0-9-]', '', regex=True)

# Split salary range
salary_split = df['Salary Estimate'].str.split('-', expand=True)

# Convert to numbers
df['Min Salary'] = pd.to_numeric(salary_split[0], errors='coerce')
df['Max Salary'] = pd.to_numeric(salary_split[1], errors='coerce')

# Average salary
df['Avg Salary'] = (df['Min Salary'] + df['Max Salary']) / 2

print("\nTop Paying Roles:")
print(df.groupby('Job Title')['Avg Salary'].mean().sort_values(ascending=False).head(10))

# -------------------------------
# STEP 6: Skills Analysis 🔥
# -------------------------------

skills_list = ['Python', 'SQL', 'Excel', 'Machine Learning', 'Java', 'Power BI']

skills_count = {}

for skill in skills_list:
    skills_count[skill] = df['Job Description'].str.contains(skill, case=False, na=False).sum()

print("\nTop Skills Demand:")
print(skills_count)

# -------------------------------
# STEP 7: Visualization
# -------------------------------

# Top Job Roles Chart
df['Job Title'].value_counts().head(10).plot(kind='bar')
plt.title("Top Job Roles")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Top Locations Chart
df['Location'].value_counts().head(10).plot(kind='bar')
plt.title("Top Locations")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Salary Chart
df.groupby('Job Title')['Avg Salary'].mean().sort_values(ascending=False).head(10).plot(kind='bar')
plt.title("Top Paying Job Roles")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Skills Chart 🔥
plt.bar(skills_count.keys(), skills_count.values())
plt.title("Top Skills Demand")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()