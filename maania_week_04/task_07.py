print("============================================================")
print("BioSkillz CodeStart — Python Foundations | Batch 01")
print("============================================================")
print("TASK 07: NumPy & pandas (Session 07)")
print("============================================================")
#
print("Name            : maania")
print("GitHub username : maaniamisbah-ux")
print("Date            : 11 December 2026")
#
#  ⚠ BEFORE YOU START
#  Practise the Session 07 examples and the Week 4 Reference Guide
#  first. Try every question yourself before asking for
#  help. Errors are part of learning!
#
#  HOW TO SUBMIT
#  1. Write your code under each question in this file.
#  2. Run the file in VS Code and make sure it works.
#  3. Rename it to:  yourname_task_07.py   (no spaces)
#                    e.g. ali_raza_task_07.py
#  4. Upload it to your GitHub repository.
#  5. Submit your GitHub link as instructed by the team.
#
#  DEADLINE: Friday, 11 December 2026, 9:00 PM (PKT)
#
#  TIP: Code shown inside comments (lines starting with #) does
#  not run. To test it, copy it below and remove the #.
# ============================================================
#
#  📂 FILES YOU NEED
#  Download students.csv from the CodeStart GitHub repo and
#  save it in the SAME folder as this file.
#  Install the libraries once, in the VS Code terminal:
#      pip install numpy pandas openpyxl   (Mac: pip3 install ...)
#  Using Google Colab? They are already installed: just upload
#  students.csv in the Files panel on the left.
# ============================================================

print("############################################################")
print("  PART A: SESSION EXERCISES (from the slides)")
print("############################################################")


import numpy as np
import pandas as pd
import os

# work inside this file's folder, so students.csv is found
os.chdir(os.path.dirname(os.path.abspath(__file__)))

print("------------------------------------------------------------")
print("Exercise 1: Predict the output")
print("------------------------------------------------------------")
# Write your prediction for each snippet. Then copy the code
# below, run it, and check.
#
# 1)  print(np.array([1, 2, 3]) * 2)
#     My prediction:
#
# 2)  print([1, 2, 3] * 2)
#     My prediction:
#
# 3)  a = np.array([4, 8, 6])
#     print(a.mean())
#     My prediction:
#
# 4)  a = np.array([5, 12, 8])
#     print(a[a > 6])
#     My prediction:
#
# 5)  df = pd.read_csv("students.csv")
#     print(df.shape)
#     My prediction:
#
# 6)  print(df["python"].max())
#     My prediction:

# 1) My prediction: [2 4 6]
print(np.array([1, 2, 3]) * 2)

# 2) My prediction: [1, 2, 3, 1, 2, 3]
print([1, 2, 3] * 2)

# 3) My prediction: 6.0
a = np.array([4, 8, 6])
print(a.mean())

# 4) My prediction: [12  8]
a = np.array([5, 12, 8])
print(a[a > 6])

# 5) My prediction: (6, 5)
df = pd.read_csv("students.csv")
print(df.shape)

# 6) My prediction: 95
print(df["python"].max())


print("------------------------------------------------------------")
print("Exercise 2: Find and fix 4 bugs")
print("------------------------------------------------------------")
# This program should show the first rows, print the Python
# average, keep group B students with 80+, and sort by marks.
# It has 4 bugs.
#
#     df = pd.read_csv("students.csv")
#     print(df.head)
#
#     print(df["Python"].mean())
#
#     top = df[df["python"] >= 80 and df["group"] == "B"]
#     ranked = df.sort_values("python", ascending=false)
#
# Hint: one bug gives no error at all. It just prints
# something strange.
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.

df = pd.read_csv("students.csv")
print(df.head())                      # Bug 1: df.head needs () -> df.head()  (no error, but prints a strange object)

print(df["python"].mean())            # Bug 2: column name is "python" (lowercase), not "Python"

top = df[(df["python"] >= 80) & (df["group"] == "B")]   # Bug 3: 'and' doesn't work on columns -> use & with brackets around each condition
ranked = df.sort_values("python", ascending=False)      # Bug 4: it is False (capital F), not false
print(top)
print(ranked)



print("------------------------------------------------------------")
print("Exercise 3: Attendance check")
print("------------------------------------------------------------")
# Using students.csv:
#   1. Print the average attendance, rounded to 2 decimals
#   2. Print the students with attendance below 80
#   3. Add a column "passed" that is True when python >= 50
#   4. Save everything to results.csv (index=False)
#
# Expected output:
#   Average attendance: 85.83
#      name  attendance
#   2  Omar          75
#   4  Zain          70
#   Saved results.csv
#
# Bonus: print the average attendance of each group using
# groupby.
#
# Write your code below:

df = pd.read_csv("students.csv")

# 1. Average attendance rounded to 2 decimals
print("Average attendance:", round(df["attendance"].mean(), 2))

# 2. Students with attendance below 80
print(df[df["attendance"] < 80][["name", "attendance"]])

# 3. New column "passed": True when python >= 50
df["passed"] = df["python"] >= 50

# 4. Save everything to results.csv without the index column
df.to_csv("results.csv", index=False)
print("Saved results.csv")

# Bonus: average attendance of each group
print(df.groupby("group")["attendance"].mean())



print("------------------------------------------------------------")
print(" PART B: TASKS")
print("------------------------------------------------------------")

# ------------------------------------------------------------
print("Task 1: NumPy marks")
print("------------------------------------------------------------")
# 1. Make a NumPy array of 8 marks (any values out of 100).
# 2. Print the mean, max and min.
# 3. Print only the marks ABOVE the mean (use a mask).
# 4. Count how many marks are 80 or more.
# 5. Add 5 bonus marks to every student and print the new array.
#
# Example with [72, 95, 64, 88, 45, 81, 77, 90]:
#   Mean: 76.5   Max: 95   Min: 45
#   Above mean: [95 88 81 77 90]
#   80 or more: 4
#   With bonus: [ 77 100  69  93  50  86  82  95]
#
# Write your code below:
marks = np.array([72, 95, 64, 88, 45, 81, 77, 90])   # 1. array of 8 marks

# 2. mean, max, min
print("Mean:", marks.mean(), " Max:", marks.max(), " Min:", marks.min())

# 3. marks above the mean (boolean mask)
print("Above mean:", marks[marks > marks.mean()])

# 4. count of marks 80 or more (True counts as 1, so sum() counts them)
print("80 or more:", (marks >= 80).sum())

# 5. add 5 bonus marks to everyone
print("With bonus:", marks + 5)



print("------------------------------------------------------------")
print("Task 2: Predict the output")
print("------------------------------------------------------------")
# Write your prediction first, then run the code to check.
# If your prediction was wrong, write one line explaining why.
#
# 1)  print(np.array([10, 20, 30]) + np.array([1, 2, 3]))
#     My prediction:
#
# 2)  a = np.array([4, 7, 9, 2])
#     print(a[a % 2 == 0])
#     My prediction:
#
# 3)  print(np.arange(1, 6))
#     My prediction:
#
# 4)  df = pd.DataFrame({"x": [1, 2, 3], "y": [4, 5, 6]})
#     print(df.shape)
#     My prediction:
#
# 5)  print(df["y"].sum())
#     My prediction:
#
# 6)  print(len(df[df["x"] > 1]))
#     My prediction:


# 1) My prediction: [11 22 33]
print(np.array([10, 20, 30]) + np.array([1, 2, 3]))

# 2) My prediction: [4 2]
a = np.array([4, 7, 9, 2])
print(a[a % 2 == 0])

# 3) My prediction: [1 2 3 4 5]
print(np.arange(1, 6))

# 4) My prediction: (3, 2)
df = pd.DataFrame({"x": [1, 2, 3], "y": [4, 5, 6]})
print(df.shape)

# 5) My prediction: 15
print(df["y"].sum())

# 6) My prediction: 2
print(len(df[df["x"] > 1]))



print("------------------------------------------------------------")
print("Task 3: Find and fix the bugs")
print("------------------------------------------------------------")
# This program should print the table's size, print the Python
# average, keep students with attendance above 80 AND python
# above 60, and save them to good.csv. It has 4 bugs.
#
#     df = pd.read_csv("students.csv")
#     print(df.shape())
#
#     avg = df["python"].mean
#     print("Average:", avg)
#
#     good = df[df["attendance"] > 80 & df["python"] > 60]
#     good.to_csv("good.csv", index=false)
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.

print("\n--- Task 3 (fixed) ---")
df = pd.read_csv("students.csv")
print(df.shape)                       # Bug 1: shape is an attribute, not a function -> no ()

avg = df["python"].mean()             # Bug 2: mean needs () to actually run
print("Average:", avg)

good = df[(df["attendance"] > 80) & (df["python"] > 60)]   # Bug 3: & is evaluated first, so each condition needs its own brackets
good.to_csv("good.csv", index=False)  # Bug 4: it is False (capital F), not false



print("------------------------------------------------------------")
print("Task 4: Analyse students.csv")
print("------------------------------------------------------------")
# Load students.csv and answer each question with code:
#   1. How many rows and columns? Show the first 3 rows.
#   2. Who is the topper in python? (name and marks)
#   3. What is the average of python and of biology?
#   4. How many values are missing in each column?
#   5. What is the average python mark of each group?
#   6. Add a "grade" column using your get_grade() function
#      from Task 06 and .apply()
#   7. Sort by python, highest first, and save the result to
#      class_report.xlsx (index=False)
#
# Some expected answers:
#   (6, 5)
#   Topper: Sara 95
#   Group averages: A 60.3, B 88.0
#
# Write your code below:

df = pd.read_csv("students.csv")

# 1. rows and columns + first 3 rows
print(df.shape)
print(df.head(3))

# 2. topper in python (idxmax gives the row of the highest mark)
top_row = df.loc[df["python"].idxmax()]
print("Topper:", top_row["name"], top_row["python"])

# 3. averages of python and biology (missing values are skipped automatically)
print("Python average:", df["python"].mean())
print("Biology average:", df["biology"].mean())

# 4. missing values in each column
print(df.isnull().sum())

# 5. average python mark of each group
print(df.groupby("group")["python"].mean())

# 6. grade column using get_grade() from Task 06 + .apply()
# get_grade() copied from my Task 06
def get_grade(marks):
    """Return the letter grade for the marks."""
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 50:
        return "D"
    return "F"

df["grade"] = df["python"].apply(get_grade)
print(df[["name", "python", "grade"]])

# 7. sort by python (highest first) and save to Excel
report = df.sort_values("python", ascending=False)
report.to_excel("class_report.xlsx", index=False)
print("Saved class_report.xlsx")

print("------------------------------------------------------------")
print("Task 5: Your field")
print("------------------------------------------------------------")
# Make a small dataset from YOUR subject, with at least
# 6 rows and 3 columns. Either:
#   - create a CSV file in Excel or a text editor, or
#   - build a DataFrame from a dictionary (Session 05!)
#
# Ideas: lab readings (sample, temperature, pH), plant growth
# (plant, week, height), patient data (age, weight, BP),
# sales (item, city, units).
#
# Then:
#   1. Show it with head() and describe()
#   2. Filter rows with one condition
#   3. Sort by one column
#   4. Use groupby (if you have a category column)
#   5. Save your result to a CSV or Excel file
# Add a comment above each step saying what it shows.
#
# Write your code below:
plants = pd.DataFrame({
    "plant":  ["P1", "P2", "P3", "P4", "P5", "P6"],
    "group":  ["Control", "Control", "Control", "Fertilizer", "Fertilizer", "Fertilizer"],
    "height": [10.5, 11.2, 9.8, 14.1, 15.3, 13.6],
})

# Step 1: first rows and summary statistics (count, mean, min, max...)
print(plants.head())
print(plants.describe())

# Step 2: filter with one condition - plants taller than 12 cm
print(plants[plants["height"] > 12])

# Step 3: sort by height, tallest first
print(plants.sort_values("height", ascending=False))

# Step 4: groupby - average height of each group
print(plants.groupby("group")["height"].mean())

# Step 5: save result to a CSV file
plants.to_csv("plant_growth.csv", index=False)
print("Saved plant_growth.csv")