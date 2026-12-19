# Name:Nitish Kumar Rajak
# ERP ID: RU-25-10914
# Unit: 5
# Question: 5.2

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

folder = Path(__file__).resolve().parent
rng = np.random.default_rng(42)

subjects = ["Math", "Python", "Physics", "English", "Science"]

df = pd.DataFrame(
    rng.integers(40, 101, (25, 5)),
    columns=subjects
)

df["Total"] = df[subjects].sum(axis=1)
df["Percent"] = df["Total"] / 5

def grade(p):
    if p >= 75:
        return "A"
    elif p >= 60:
        return "B"
    elif p >= 50:
        return "C"
    elif p >= 40:
        return "D"
    return "F"

df["Grade"] = df["Percent"].apply(grade)
df.to_csv(folder / "student_scores.csv", index=False)

avg = df[subjects].mean()

# Bar Chart
plt.figure(figsize=(8, 5))
bars = plt.bar(subjects, avg,
               color=["blue", "orange", "green", "purple", "red"],
               label="Average")
plt.bar_label(bars, fmt="%.1f")
plt.title("Subject Averages")
plt.ylabel("Marks")
plt.grid(axis="y", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(folder / "subject_bar.png", dpi=300)
plt.close()

# Pie Chart
counts = df["Grade"].value_counts()

plt.figure(figsize=(6, 5))
plt.pie(
    counts,
    labels=counts.index,
    autopct="%1.1f%%",
    explode=[0.1] + [0] * (len(counts) - 1)
)
plt.title("Grade Distribution")
plt.tight_layout()
plt.savefig(folder / "grade_pie.png", dpi=300)
plt.close()

# Histogram
plt.figure(figsize=(8, 5))
plt.hist(df["Percent"], bins=8, color="skyblue",
         edgecolor="black", label="Students")
plt.title("Student Percentages")
plt.xlabel("Percentage")
plt.ylabel("Count")
plt.grid(axis="y", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(folder / "percentage_hist.png", dpi=300)
plt.close()

print("Subject averages:")
print(avg)
print("Charts saved successfully")