# Practical 8 - Simple Version with REAL Data + Basic Cleaning

import pandas as pd
import matplotlib.pyplot as plt

# ----------------------------
# RESULT TEXT FOR UIPATH
# ----------------------------
result_to_send = """
Practical 8 - RPA Data Analytics

Status: Script ran successfully.

Charts generated:
- pie.png
- line.png
- box.png
- scatter.png
- kde.png

Research Question:
How do job types, posting trends, and job descriptions differ across job categories?
"""

# ----------------------------
# PATHS
# ----------------------------
DATASET_1 = r"C:\Users\Xin Yi\Downloads\Term2\PDAS\Practical8\postings.csv"  # job postings dataset
DATASET_2 = r"C:\Users\Xin Yi\Downloads\Term2\PDAS\Practical8\job_descriptions.csv"   # job descriptions dataset

BASE_PATH = r"C:\Users\Xin Yi\Downloads\Term2\PDAS\Practical8"

# ----------------------------
# LOAD DATA
# ----------------------------
df1 = pd.read_csv(DATASET_1)
df2 = pd.read_csv(DATASET_2)

# ----------------------------
# BASIC CLEANING
# ----------------------------
df1 = df1.drop_duplicates()
df2 = df2.drop_duplicates()

# ⚠️ CHANGE THESE COLUMN NAMES TO MATCH YOUR CSV FILES
# Dataset 1 columns
COL_JOB_TYPE = "work_type"        # or "work_type" or "employment_type"
COL_POST_DATE = "posting_date"   # or "date" or "listed_time"

# Dataset 2 columns
COL_CATEGORY = "job_category"    # or "category"
COL_DESCRIPTION = "job_description"
COL_SKILLS = "skills"

# Clean dataset 1
df1[COL_JOB_TYPE] = df1[COL_JOB_TYPE].astype(str)
df1[COL_POST_DATE] = pd.to_datetime(df1[COL_POST_DATE], errors="coerce")
df1 = df1.dropna(subset=[COL_POST_DATE])

# Clean dataset 2
df2[COL_DESCRIPTION] = df2[COL_DESCRIPTION].astype(str)
df2 = df2.dropna(subset=[COL_CATEGORY])

# Create description length
df2["desc_length"] = df2[COL_DESCRIPTION].apply(len)

# Create skill count (simple version: count commas + 1)
if COL_SKILLS in df2.columns:
    df2["skill_count"] = df2[COL_SKILLS].astype(str).apply(lambda x: len(x.split(",")))
else:
    df2["skill_count"] = 0

# ----------------------------
# 1) PIE CHART (Job type distribution)
# ----------------------------
job_counts = df1[COL_JOB_TYPE].value_counts()

plt.figure()
plt.pie(job_counts.values, labels=job_counts.index, autopct="%1.1f%%")
plt.title("Distribution of Job Types")
plt.tight_layout()
plt.savefig(BASE_PATH + r"\pie.png", dpi=300, bbox_inches="tight")
plt.close()

# ----------------------------
# 2) LINE CHART (Postings over time)
# ----------------------------
df1["post_month"] = df1[COL_POST_DATE].dt.to_period("M").dt.to_timestamp()
post_counts = df1.groupby("post_month").size()

plt.figure()
plt.plot(post_counts.index, post_counts.values, marker="o")
plt.title("Job Postings Over Time")
plt.xlabel("Month")
plt.ylabel("Number of Postings")
plt.tight_layout()
plt.savefig(BASE_PATH + r"\line.png", dpi=300, bbox_inches="tight")
plt.close()

# ----------------------------
# 3) BOXPLOT (Description length by category)
# ----------------------------
# Take top 5 categories to avoid messy plot
top_cats = df2[COL_CATEGORY].value_counts().head(5).index
box_df = df2[df2[COL_CATEGORY].isin(top_cats)]

groups = []
labels = []

for cat, sub in box_df.groupby(COL_CATEGORY):
    groups.append(sub["desc_length"].values)
    labels.append(cat)

plt.figure()
plt.boxplot(groups, labels=labels, showfliers=False)
plt.title("Description Length by Category")
plt.xlabel("Job Category")
plt.ylabel("Description Length")
plt.tight_layout()
plt.savefig(BASE_PATH + r"\box.png", dpi=300, bbox_inches="tight")
plt.close()

# ----------------------------
# 4) SCATTERPLOT (Skill count vs description length)
# ----------------------------
sample_df = df2.sample(min(len(df2), 5000), random_state=1)

plt.figure()
plt.scatter(sample_df["skill_count"], sample_df["desc_length"])
plt.title("Skill Count vs Description Length")
plt.xlabel("Skill Count")
plt.ylabel("Description Length")
plt.tight_layout()
plt.savefig(BASE_PATH + r"\scatter.png", dpi=300, bbox_inches="tight")
plt.close()

# ----------------------------
# 5) KDE CHART (Distribution of description length)
# ----------------------------
plt.figure()
df2["desc_length"].plot(kind="kde")
plt.title("Distribution of Description Length")
plt.xlabel("Description Length")
plt.tight_layout()
plt.savefig(BASE_PATH + r"\kde.png", dpi=300, bbox_inches="tight")
plt.close()

# ----------------------------
# WRITE RESULT FOR UIPATH
# ----------------------------
with open(BASE_PATH + r"\results.txt", "w", encoding="utf-8") as f:
    f.write(str(result_to_send))

print("✅ Practical 8 finished. Files saved in:", BASE_PATH)
