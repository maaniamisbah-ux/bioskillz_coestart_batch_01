print("============================================================")
print("BioSkillz CodeStart — Python Foundations | Batch 01")
print("TASK 06: Functions & Libraries (Session 06)")
print("============================================================")


print("Name            : maania")
print("GitHub username : maaniamisbah-ux")
print("Date            : 7 December 2026")

#  ⚠ BEFORE YOU START
#  Practise the Session 06 examples and the Week 3 Reference
#  Guide first. Try every question yourself before asking for
#  help. Errors are part of learning!
#
#  HOW TO SUBMIT
#  1. Write your code under each question in this file.
#  2. Run the file in VS Code and make sure it works.
#  3. Rename it to:  yourname_task_06.py   (no spaces)
#                    e.g. ali_raza_task_06.py
#  4. Upload it to your GitHub repository.
#  5. Submit your GitHub link as instructed by the team.
#
#  DEADLINE: Friday, 4 December 2026, 9:00 PM (PKT)
#
#  TIP: Code shown inside comments (lines starting with #) does
#  not run. To test it, copy it below and remove the #.
# ============================================================
#
#  📂 FILES YOU NEED
#  Download marks.csv from the CodeStart GitHub repo and save
#  it in the SAME folder as this file (needed for Task 4).
#  Install the libraries once, in the VS Code terminal:
#      pip install pandas openpyxl     (Mac: pip3 install ...)
# ============================================================

import csv
import math
import os
from math import ceil

from health import calc_bmi, bmi_category   # health.py must be in the same folder

# work inside this file's folder, so marks.csv is found
os.chdir(os.path.dirname(os.path.abspath(__file__)))


print("############################################################")
print("PART A: SESSION EXERCISES")
print("############################################################")

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------
# Write your prediction for each snippet. Then copy the code
# below, run it, and check.
#
# 1)  def f(x):
#         return x * 2
#     print(f(4))
#     My prediction:
#
# 2)  def g():
#         print("Hi")
#     r = g()
#     print(r)
#     My prediction:
#
# 3)  def h(a, b=10):
#         return a + b
#     print(h(5))
#     My prediction:
#
# 4)  print(round(7.456, 1))
#     My prediction:
#
# 5)  import math
#     print(math.sqrt(49))
#     My prediction:
#
# 6)  for i, c in enumerate("ab"):
#         print(i, c)
#     My prediction:

print("\n--- Exercise 1 ---")

# 1) My prediction: 8
def f(x):
    return x * 2
print(f(4))

# 2) My prediction: Hi, then None
def g():
    print("Hi")
r = g()
print(r)

# 3) My prediction: 15
def h(a, b=10):
    return a + b
print(h(5))

# 4) My prediction: 7.5
print(round(7.456, 1))

# 5) My prediction: 7.0
print(math.sqrt(49))

# 6) My prediction: 0 a, then 1 b
for i, c in enumerate("ab"):
    print(i, c)


# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------
# This program should print the average of 72 and 95, then
# print the square root of 16. It has 4 bugs.
#
#     def average(nums)
#         total = sum(nums)
#         avg = total / len(nums)
#
#     result = average(72, 95)
#     print(f"Average: {result}")
#
#     import maths
#     print(maths.sqrt(16))
#
# Hint: one bug gives no error at all. The average prints as
# None. Why?
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.


print("\n--- Exercise 2 ---")

def average(nums):              # Fix 1: SyntaxError, colon was missing
    total = sum(nums)
    avg = total / len(nums)
    return avg                  # Fix 2: no error, but without return the result is None

result = average([72, 95])      # Fix 3: TypeError, pass one list, not two numbers
print(f"Average: {result}")

print(math.sqrt(16))            # Fix 4: ModuleNotFoundError, the module is math, not maths


# ------------------------------------------------------------
# Exercise 3: BMI calculator
# ------------------------------------------------------------
# Write two functions:
#   calc_bmi(weight, height)  -> returns weight / height ** 2
#   bmi_category(bmi)         -> returns "Underweight" (below
#                                18.5), "Normal" (below 25),
#                                "Overweight" (below 30) or
#                                "Obese"
# Then ask for weight (kg) and height (m), call both
# functions, and print the result rounded to 2 decimals.
#
# Example:
#   Weight (kg): 68
#   Height (m): 1.72
#   BMI: 22.99 (Normal)
#
# Bonus: move both functions into health.py and import them.
#
# Write your code below:

print("\n--- Exercise 3 ---")

weight = float(input("Weight (kg): "))
height = float(input("Height (m): "))
bmi = calc_bmi(weight, height)
print(f"BMI: {bmi:.2f} ({bmi_category(bmi)})")


print("############################################################")
print("PART B: TASKS")
print("############################################################")

# ------------------------------------------------------------
# Task 1: Three functions
# ------------------------------------------------------------
# Write these three functions. Each one must RETURN its answer
# (not print it) and have a one-line docstring.
#   circle_area(r) -> the area of a circle (use math.pi)
#   is_even(n)     -> True if n is even, otherwise False
#   c_to_f(c)      -> Celsius to Fahrenheit (c * 9 / 5 + 32)
# Then call each one with test values and print the results.
#
# Example:
#   circle_area(3) -> 28.27   (rounded to 2 decimals)
#   is_even(7)     -> False
#   c_to_f(37)     -> 98.6
#
# Write your code below:

print("\n--- Task 1 ---")

def circle_area(r):
    """Return the area of a circle."""
    return math.pi * r ** 2

def is_even(n):
    """Return True if n is even, otherwise False."""
    return n % 2 == 0

def c_to_f(c):
    """Convert Celsius to Fahrenheit."""
    return c * 9 / 5 + 32

print(round(circle_area(3), 2))
print(is_even(7))
print(c_to_f(37))


# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------
# Write your prediction first, then run the code to check.
# If your prediction was wrong, write one line explaining why.
#
# 1)  def greet(name, greeting="Hello"):
#         return f"{greeting}, {name}!"
#     print(greet("Sara", "Salam"))
#     My prediction:
#
# 2)  def add(a, b):
#         print(a + b)
#     x = add(2, 3)
#     print(x)
#     My prediction:
#
# 3)  def min_max(nums):
#         return min(nums), max(nums)
#     print(min_max([4, 9, 1]))
#     My prediction:
#
# 4)  print(divmod(17, 5))
#     My prediction:
#
# 5)  print(sorted(["kiwi", "fig", "mango"], key=len))
#     My prediction:
#
# 6)  from math import ceil
#     print(ceil(4.1))
#     My prediction:

print("\n--- Task 2 ---")

# 1) My prediction: Salam, Sara!
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"
print(greet("Sara", "Salam"))

# 2) My prediction: 5, then None
def add(a, b):
    print(a + b)
x = add(2, 3)
print(x)

# 3) My prediction: (1, 9)
def min_max(nums):
    return min(nums), max(nums)
print(min_max([4, 9, 1]))

# 4) My prediction: (3, 2)
print(divmod(17, 5))

# 5) My prediction: ['fig', 'kiwi', 'mango']
print(sorted(["kiwi", "fig", "mango"], key=len))

# 6) My prediction: 5
print(ceil(4.1))


# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------
# This program should define a function that returns the
# total of a list, call it, and save the total to total.txt.
# It has 4 bugs.
#
#     def get_total(nums):
#         total = 0
#         for n in nums:
#             total += n
#     return total
#
#     result = get_total([10, 20, 30])
#     print(total)
#
#     with open("total.txt", "r") as f:
#         f.write(result)
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.
# Hint: write() only accepts strings.

print("\n--- Task 3 ---")

def get_total(nums):
    total = 0
    for n in nums:
        total += n
    return total                      # Fix 1: SyntaxError, return must be inside the function

result = get_total([10, 20, 30])
print(result)                         # Fix 2: NameError, total only exists inside the function

with open("total.txt", "w") as file:  # Fix 3: "r" is for reading, writing needs "w"
    file.write(str(result))           # Fix 4: TypeError, write() only accepts strings


# ------------------------------------------------------------
# Task 4: Grade report from a CSV file
# ------------------------------------------------------------
# marks.csv looks like this:
#     name,marks
#     Ali,72
#     Sara,95
#     Omar,64
#     Hina,88
#
# 1. Write a function get_grade(marks) that returns:
#      A (90+), B (80+), C (70+), D (50+), otherwise F
# 2. Read marks.csv with csv.DictReader.
#    Remember: the marks come in as strings, so use int().
# 3. For each student, build a line like  "Ali: 72 - C"
# 4. Print every line and save them all to report.txt
# 5. Print the class average at the end.
#
# Expected output:
#   Ali: 72 - C
#   Sara: 95 - A
#   Omar: 64 - D
#   Hina: 88 - B
#   Class average: 79.75
#
# Bonus: read the same file with pandas (pd.read_csv) and
# print df["marks"].mean() to check your average.
#
# Write your code below:

print("\n--- Task 4 ---")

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

lines = []
all_marks = []

with open("marks.csv") as file:
    for row in csv.DictReader(file):
        m = int(row["marks"])
        all_marks.append(m)
        lines.append(f"{row['name']}: {m} - {get_grade(m)}")

with open("report.txt", "w") as file:
    file.write("\n".join(lines))

print("\n".join(lines))
print("Class average:", sum(all_marks) / len(all_marks))

# Bonus: check the average with pandas
try:
    import pandas as pd
    df = pd.read_csv("marks.csv")
    print("Pandas average:", df["marks"].mean())
except ImportError:
    print("pandas is not installed. Run: pip install pandas openpyxl")


# ------------------------------------------------------------
# Task 5: Your field (Option A: GC content)
# ------------------------------------------------------------
# Turn a calculation from YOUR field into a function. It must
# take parameters, return a value and have a docstring.
# Choose ONE option (or create your own):
#
#   Option A: GC content
#     gc_content(seq) returns the percentage of G and C in a
#     DNA sequence.
#     Example: gc_content("ATGCGC") -> 66.67
#
#   Option B: Dilution calculator (C1V1 = C2V2)
#     dilution_volume(c1, c2, v2) returns V1, the volume of
#     stock you need.
#     Example: dilution_volume(10, 2, 50) -> 10.0
#
#   Option C: Your own idea
#     Any formula from your subject. Describe it in a comment
#     first, then call your function with at least 2 test
#     values.
#
# Write your code below:

print("\n--- Task 5 ---")

def gc_content(seq):
    """Return the percentage of G and C in a DNA sequence."""
    seq = seq.upper()
    gc = seq.count("G") + seq.count("C")
    return round(gc / len(seq) * 100, 2)

print(gc_content("ATGCGC"))
print(gc_content("ATATGC"))
