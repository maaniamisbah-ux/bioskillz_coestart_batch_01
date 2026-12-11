# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 04: Lists & Tuples (Session 04)
# ============================================================
#
print("Name            : maania")
print("GitHub username : maaniamisbah-ux")
print("Date            : 27 November 2026")
#
#  ⚠ BEFORE YOU START
#  Practise the Session 04 examples and the Week 2 Reference
#  Guide first. Try every question yourself before asking for
#  help. Errors are part of learning!
#
#  HOW TO SUBMIT
#  1. Write your code under each question in this file.
#  2. Run the file in VS Code and make sure it works.
#  3. Rename it to:  yourname_task_04.py   (no spaces)
#                    e.g. ali_raza_task_04.py
#  4. Upload it to your GitHub repository.
#  5. Submit your GitHub link as instructed by the team.
#
#  DEADLINE: Friday, 27 November 2026, 9:00 PM (PKT)
#
#  TIP: Code shown inside comments (lines starting with #) does
#  not run. To test it, copy it below and remove the #.
# ============================================================


print("############################################################")
print("  PART A: SESSION EXERCISES (from the slides)")
print("############################################################")

print("------------------------------------------------------------")
print("Exercise 1: Predict the output")
print("------------------------------------------------------------")
# Write your prediction for each snippet. Then copy the code
# below, run it, and check.
#
# 1)  nums = [3, 1, 2]
#     nums.append(5)
#     print(nums)
#     My prediction:
#
# 2)  print([10, 20, 30, 40][1:3])
#     My prediction:
#
# 3)  a = [1, 2]
#     b = a
#     b.append(3)
#     print(a)
#     My prediction:
#
# 4)  x = [5, 2, 8]
#     print(x.sort())
#     My prediction:
#
# 5)  t = (5,)
#     print(type(t))
#     My prediction:
#
# 6)  print(len([[1, 2], [3, 4]]))
#     My prediction:

# 1) My prediction: [3, 1, 2, 5]
print("1)")
nums = [3, 1, 2]
nums.append(5)
print(nums)

# 2) My prediction: [20, 30]   (index 1 up to, but not including, index 3)
print("2)")
print([10, 20, 30, 40][1:3])

# 3) My prediction: [1, 2, 3]   (b = a does not copy; both names point to the same list)
print("3)")
a = [1, 2]
b = a
b.append(3)
print(a)

# 4) My prediction: None   (.sort() sorts the list but returns None)
print("4)")
x = [5, 2, 8]
print(x.sort())

# 5) My prediction: <class 'tuple'>   (the comma makes it a tuple)
print("5)")
t = (5,)
print(type(t))

# 6) My prediction: 2   (the outer list has 2 items, each is a list)
print("6)")
print(len([[1, 2], [3, 4]]))

print("------------------------------------------------------------")
print("Exercise 2: Find and fix 4 bugs")
print("------------------------------------------------------------")
# This program should add 88 and 50 to the list, print the
# last mark, print the sorted list, and then try to change a
# point. It has 4 bugs.
#
#     marks = [72, 95, 64]
#     marks.append(88, 50)
#     print("Last:", marks[5])
#
#     best = marks.sort()
#     print("Sorted:", best)
#
#     point = (3, 4)
#     point[0] = 5
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.

print("--- Exercise 2 ---")

marks = [72, 95, 64]
marks.append(88)                 # Bug 1 (TypeError): append() takes only ONE item, so append 88 and 50 separately
marks.append(50)
print("Last:", marks[-1])        # Bug 2 (IndexError): the list has 5 items, so the last index is 4, not 5; marks[-1] always gives the last item

best = sorted(marks)             # Bug 3 (wrong result, no error): marks.sort() returns None; sorted() returns the new sorted list
print("Sorted:", best)

point = (3, 4)
point = (5, point[1])            # Bug 4 (TypeError): tuples are immutable, so point[0] = 5 is not allowed; make a new tuple instead
print("Point:", point)



print("------------------------------------------------------------")
print("Exercise 3: To-do list manager")
print("------------------------------------------------------------")
# Write a program with a menu that repeats (while True):
#   1. Add a task      -> ask for a task and append it
#   2. Remove a task   -> ask for a task and remove it
#                         (print a message if it isn't there)
#   3. Show tasks      -> print each task with its number
#   4. Quit            -> break
#
# Example:
#   1) Add  2) Remove  3) Show  4) Quit
#   Choose: 1
#   Task: Practise loops
#   Choose: 3
#   1. Practise loops
#
# Write your code below:

tasks = []

while True:
    print("1) Add  2) Remove  3) Show  4) Quit")
    choice = input("Choose: ")

    if choice == "1":
        task = input("Task: ")
        tasks.append(task)
    elif choice == "2":
        task = input("Task to remove: ")
        if task in tasks:
            tasks.remove(task)
            print("Removed:", task)
        else:
            print("That task is not in the list.")
    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks yet.")
        else:
            for i in range(len(tasks)):
                print(f"{i + 1}. {tasks[i]}")
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1, 2, 3 or 4.")



print("############################################################")
print("  PART B: TASKS")
print("############################################################")

print("------------------------------------------------------------")
print("Task 1: List explorer")
print("------------------------------------------------------------")
# Ask the user to type 5 numbers on ONE line, separated by
# spaces. Turn them into a list of integers, then print:
#   - the sorted list
#   - the sum, the average, the largest and the smallest
#
# Example:
#   Enter 5 numbers: 12 5 30 8 20
#   Sorted : [5, 8, 12, 20, 30]
#   Sum    : 75
#   Average: 15.0
#   Largest: 30
#   Smallest: 5
#
# Hint: input().split() gives a list of strings. Use a loop
# with int() and append() to build a list of numbers.
#
# Write your code below:

text = input("Enter 5 numbers: ")
parts = text.split()

numbers_list = []
for p in parts:
    numbers_list.append(int(p))

numbers_list.sort()
total = sum(numbers_list)

print("Sorted  :", numbers_list)
print("Sum     :", total)
print("Average :", total / len(numbers_list))
print("Largest :", max(numbers_list))
print("Smallest:", min(numbers_list))


print("------------------------------------------------------------")
print("Task 2: Predict the output")
print("------------------------------------------------------------")
# Write your prediction first, then run the code to check.
# If your prediction was wrong, write one line explaining why.
#
# 1)  print([1, 2, 3] * 2)
#     My prediction:
#
# 2)  x = [4, 7, 1]
#     x.insert(1, 9)
#     print(x)
#     My prediction:
#
# 3)  y = [1, 2, 2, 3]
#     y.remove(2)
#     print(y)
#     My prediction:
#
# 4)  print(sorted([3, 1, 2], reverse=True))
#     My prediction:
#
# 5)  a, b, c = (1, 2, 3)
#     print(b)
#     My prediction:
#
# 6)  print(" ".join(["Code", "Start"]))
#     My prediction:

# 1) My prediction: [1, 2, 3, 1, 2, 3]   (* repeats the list)
print("1)")
print([1, 2, 3] * 2)

# 2) My prediction: [4, 9, 7, 1]   (insert puts 9 at index 1)
print("2)")
x = [4, 7, 1]
x.insert(1, 9)
print(x)

# 3) My prediction: [1, 2, 3]   (remove deletes only the FIRST 2)
print("3)")
y = [1, 2, 2, 3]
y.remove(2)
print(y)

# 4) My prediction: [3, 2, 1]
print("4)")
print(sorted([3, 1, 2], reverse=True))

# 5) My prediction: 2   (tuple unpacking: a=1, b=2, c=3)
print("5)")
a, b, c = (1, 2, 3)
print(b)

# 6) My prediction: Code Start
print("6)")
print(" ".join(["Code", "Start"]))


print("------------------------------------------------------------")
print("Task 3: Find and fix the bugs")
print("------------------------------------------------------------")
# This program should add "zara" to the list, print every
# name in title case, remove "sara", and print the total.
# It has 4 bugs.
#
#     names = ["ali", "sara", "omar"]
#     names.add("zara")
#
#     for i in range(len(names) + 1):
#         print(names[i].title())
#
#     names.remove("Sara")
#     print("Total:", len(names)
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.

print("--- Task 3 ---")

names = ["ali", "sara", "omar"]
names.append("zara")                 # Bug 1 (AttributeError): lists have no .add(); use .append()

for i in range(len(names)):          # Bug 2 (IndexError): len(names) + 1 goes one index too far
    print(names[i].title())

names.remove("sara")                 # Bug 3 (ValueError): the list has "sara" in lowercase, not "Sara"
print("Total:", len(names))          # Bug 4 (SyntaxError): closing bracket ")" was missing




print("------------------------------------------------------------")
print("Task 4: Remove duplicates (without sets)")
print("------------------------------------------------------------")
# Start with this list:
#     numbers = [3, 7, 3, 9, 7, 1, 3]
# Build a NEW list that keeps only the first copy of each
# number, in the original order. Use a loop and "not in".
#
# Expected output:
#   [3, 7, 9, 1]
#
# (In Session 05 you'll learn sets, which make this easier.)
#
# Write your code below:

numbers = [3, 7, 3, 9, 7, 1, 3]
unique = []

for n in numbers:
    if n not in unique:
        unique.append(n)

print(unique)    # Output: [3, 7, 9, 1]


print("------------------------------------------------------------")
print("Task 5: Your field")
print("------------------------------------------------------------")
# Solve a small problem from YOUR field using lists or tuples.
# Choose ONE option (or create your own):
#
#   Option A: Codons
#     Ask for a DNA sequence (e.g. ATGGCCTAA). Split it into a
#     list of 3-letter codons using slicing in a loop, then
#     print the list and the number of codons.
#     Example: ['ATG', 'GCC', 'TAA'] -> 3 codons
#
#   Option B: Readings above a threshold
#     Store at least 6 lab readings in a list. Ask for a
#     threshold value and print a new list of the readings
#     above it, plus how many there are.
#
#   Option C: Your own idea
#     Any problem from your subject that uses a list or tuple.
#     Describe it in a comment first.
#
# Write your code below:

# Option A: Codons

dna = input("Enter a DNA sequence (e.g. ATGGCCTAA): ").upper()

codons = []
for i in range(0, len(dna) - 2, 3):      # step of 3; only complete 3-letter codons are taken
    codons.append(dna[i:i + 3])

print(codons, "->", len(codons), "codons")