import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("reports", exist_ok=True)

# Load dataset
df = pd.read_csv("data/netflix_titles.csv")

print("Original Shape:", df.shape)

# --------------------
# Data Cleaning
# --------------------

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing values
df["director"] = df["director"].fillna("Unknown")
df["cast"] = df["cast"].fillna("Not Available")
df["country"] = df["country"].fillna("Unknown")
df["rating"] = df["rating"].fillna("Not Rated")

# Drop rows where title is missing
df = df.dropna(subset=["title"])

print("Cleaned Shape:", df.shape)

# Save cleaned dataset
df.to_csv("reports/cleaned_netflix_data.csv", index=False)

# --------------------
# Generate Report
# --------------------

report = f"""
DATA CLEANING REPORT
====================

Total Records : {len(df)}

Total Columns : {len(df.columns)}

Missing Values:

{df.isnull().sum()}

Movies:
{len(df[df['type']=='Movie'])}

TV Shows:
{len(df[df['type']=='TV Show'])}

Top 5 Countries:

{df['country'].value_counts().head()}

Top 5 Ratings:

{df['rating'].value_counts().head()}
"""

with open("reports/summary_report.txt", "w", encoding="utf-8") as f:
    f.write(report)

# --------------------
# Visualization
# --------------------

type_counts = df["type"].value_counts()

plt.figure(figsize=(6, 5))
type_counts.plot(kind="bar")
plt.title("Movies vs TV Shows")
plt.xlabel("Type")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("reports/movies_vs_tvshows.png")

# Top 10 countries
plt.figure(figsize=(10, 5))
df["country"].value_counts().head(10).plot(kind="bar")
plt.title("Top 10 Countries")
plt.ylabel("Number of Titles")
plt.tight_layout()
plt.savefig("reports/top_countries.png")

print("Project Completed Successfully!")