# Name: Priyanshu Kumar
# ERP/Roll No.: RU-25-11046
# Unit: 5 | Question: 5.2

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

folder = Path(__file__).resolve().parent
students = [
    ("Aarav", 82, 75, 91, 78, 85), ("Meera", 67, 72, 70, 69, 74),
    ("Kabir", 91, 88, 95, 90, 93), ("Anaya", 55, 62, 58, 64, 60),
    ("Rohan", 43, 48, 51, 46, 50), ("Isha", 76, 81, 79, 84, 80),
    ("Dev", 88, 85, 82, 90, 87), ("Sara", 95, 92, 96, 94, 98),
    ("Arjun", 61, 65, 63, 60, 67), ("Diya", 72, 74, 76, 71, 73),
    ("Neil", 38, 42, 40, 35, 44), ("Tara", 84, 86, 80, 88, 82),
    ("Vivaan", 69, 66, 71, 68, 70), ("Myra", 78, 80, 77, 82, 79),
    ("Reyansh", 52, 55, 50, 58, 54), ("Aadhya", 90, 89, 92, 91, 94),
    ("Ishaan", 64, 68, 62, 66, 65), ("Kiara", 47, 50, 45, 49, 48),
    ("Advik", 73, 77, 75, 72, 76), ("Saanvi", 86, 83, 88, 85, 90),
]
subjects = ["Python", "Maths", "DBMS", "English", "AI"]
df = pd.DataFrame(students, columns=["Name"] + subjects)
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)
df["Grade"] = df["Percentage"].apply(
    lambda x: "A" if x >= 80 else "B" if x >= 70 else "C" if x >= 60 else "D" if x >= 40 else "F"
)
df.to_csv(folder / "student_performance.csv", index=False)

averages = df[subjects].mean()
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)

# 1. Bar chart: average marks by subject
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(subjects, averages, label="Average marks")
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set_title("Average Marks per Subject")
ax.set_ylabel("Average marks")
ax.set_ylim(0, 110)
ax.grid(axis="y", alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig(folder / "subject_average_bar.png", dpi=300)
plt.close(fig)

# 2. Pie chart: grade distribution
fig, ax = plt.subplots(figsize=(7, 7))
values = grade_counts[grade_counts > 0]
explode = [0.10 if value == values.max() else 0 for value in values]
ax.pie(values, labels=values.index, autopct="%1.1f%%", startangle=90,
       explode=explode, shadow=True)
ax.set_title("Student Grade Distribution")
ax.legend(values.index, title="Grades", loc="best")
fig.tight_layout()
fig.savefig(folder / "grade_distribution_pie.png", dpi=300)
plt.close(fig)

# 3. Histogram: overall percentages
fig, ax = plt.subplots(figsize=(9, 5))
ax.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of students")
ax.grid(axis="y", alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig(folder / "percentage_histogram.png", dpi=300)
plt.close(fig)

print("Subject averages:\n", averages.round(2))
print("\nGrade distribution:\n", grade_counts)
print("\nStudent results:\n", df.to_string(index=False))
print("\nSaved three charts as high-resolution PNG files.")
