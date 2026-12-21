# Name: Priyanshu Kumar
# ERP/Roll No.: RU-25-11046
# Unit: 1 | Question: 1.3

students = []
n = int(input("Enter number of students: "))
if n <= 0:
    raise ValueError("Number of students must be positive.")

for i in range(n):
    print(f"\nStudent {i + 1}")
    roll = input("Roll number: ")
    name = input("Name: ")
    marks = tuple(float(input(f"Marks in subject {j + 1} (0-100): ")) for j in range(4))
    if any(m < 0 or m > 100 for m in marks):
        raise ValueError("Marks must be between 0 and 100.")
    students.append((roll, name, marks))

results = []
subject_totals = [0.0] * 4
passed_all = 0

for roll, name, marks in students:
    total = sum(marks)
    percentage = total / 4
    grade = "A" if percentage >= 80 else "B" if percentage >= 70 else "C" if percentage >= 60 else "D" if percentage >= 40 else "F"
    results.append((roll, name, marks, total, percentage, grade))
    subject_totals = [a + b for a, b in zip(subject_totals, marks)]
    if all(m >= 40 for m in marks):
        passed_all += 1

ranked = sorted(results, key=lambda x: x[4], reverse=True)
print("\nROLL  NAME                 TOTAL  PERCENT  GRADE")
for roll, name, marks, total, pct, grade in ranked:
    print(f"{roll:<5} {name:<20} {total:>5.1f} {pct:>7.2f}% {grade:>5}")

topper, lowest = ranked[0], ranked[-1]
print("\nClass topper:", topper[1], f"({topper[4]:.2f}%)")
print("Lowest scorer:", lowest[1], f"({lowest[4]:.2f}%)")
print("Subject averages:", tuple(round(x / n, 2) for x in subject_totals))
print("Students passing all subjects:", passed_all)
print("Ranked tuple:", tuple(item[1] for item in ranked))
