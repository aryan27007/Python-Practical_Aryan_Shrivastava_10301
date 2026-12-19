# Aryan Shrivastava
# RU-25-10301
# aryan.shrivastava@rungta.org

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

rng = np.random.default_rng(11)
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
df = pd.DataFrame(rng.integers(30, 100, size=(24, 5)), columns=subjects)
df.insert(0, "Student", [f"Student {i + 1}" for i in range(24)])

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100


def grade(p):
    if p >= 90:
        return "A"
    elif p >= 75:
        return "B"
    elif p >= 60:
        return "C"
    elif p >= 40:
        return "D"
    return "F"


df["Grade"] = df["Percentage"].apply(grade)
averages = df[subjects].mean()
print("Subject averages:\n", averages.round(2))
print("\nGrade counts:\n", df["Grade"].value_counts())
print(df.head())

colors = ["#4C72B0", "#55A868", "#C44E52", "#8172B2", "#CCB974"]

plt.figure(figsize=(8, 5))
bars = plt.bar(averages.index, averages.values, color=colors, label="Average marks")
for bar in bars:
    plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.8, f"{bar.get_height():.1f}", ha="center")
plt.title("Average Marks per Subject")
plt.xlabel("Subject")
plt.ylabel("Average marks")
plt.ylim(0, 100)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()
plt.savefig("bar_chart.png", dpi=300, bbox_inches="tight")
plt.close()

counts = df["Grade"].value_counts()
explode = [0.12 if i == 0 else 0 for i in range(len(counts))]
plt.figure(figsize=(7, 7))
plt.pie(counts.values, labels=counts.index, autopct="%1.1f%%", explode=explode, shadow=True, startangle=90)
plt.title("Grade Distribution")
plt.legend(counts.index, title="Grade", loc="upper right")
plt.savefig("pie_chart.png", dpi=300, bbox_inches="tight")
plt.close()

plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=8, color="#4C72B0", edgecolor="black", label="Students")
plt.title("Distribution of Overall Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of students")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()
plt.savefig("histogram.png", dpi=300, bbox_inches="tight")
plt.close()
