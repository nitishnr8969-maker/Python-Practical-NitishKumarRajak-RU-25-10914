# Name: Nitish Kumar Rajak
# ERP_ID: RU-25-10914
# Unit: 1
# Question: 1.3

students = []
n = int(input("Number of students: "))

for i in range(n):
    roll = input("Roll number: ")
    name = input("Name: ")
    marks = tuple(float(input(f"Subject {j} marks: "))
                  for j in range(1, 5))
    students.append((roll, name, marks))

students = tuple(students)

def grade(marks):
    p = sum(marks) / 4
    if min(marks) < 40:
        return "F"
    if p >= 90:
        return "A"
    elif p >= 75:
        return "B"
    elif p >= 60:
        return "C"
    return "D"

ranked = []

for roll, name, marks in students:
    total = sum(marks)
    percent = total / 4
    print(roll, name, total, percent, grade(marks))
    ranked.append((percent, name))

if ranked:
    print("Topper:", max(ranked)[1])
    print("Lowest:", min(ranked)[1])
    print("Subject averages:",
          [sum(s[2][i] for s in students) / n for i in range(4)])
    print("Passed:", sum(min(s[2]) >= 40 for s in students))
    print("Ranked names:",
          tuple(name for _, name in sorted(ranked, reverse=True)))