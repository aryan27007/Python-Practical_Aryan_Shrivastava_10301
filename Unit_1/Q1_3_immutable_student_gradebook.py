# Aryan Shrivastava
# RU-25-10301
# aryan.shrivastava@rungta.org

def letter_grade(pct):
    if pct >= 90:
        return "A"
    elif pct >= 75:
        return "B"
    elif pct >= 60:
        return "C"
    elif pct >= 40:
        return "D"
    return "F"


n = int(input("Number of students: "))
records = []
for _ in range(n):
    roll = input("Roll no: ")
    name = input("Name: ")
    marks = tuple(float(input(f"Marks in subject {i + 1} (out of 100): ")) for i in range(4))
    records.append((roll, name, marks))
students = tuple(records)

results = []
for roll, name, (m1, m2, m3, m4) in students:
    total = m1 + m2 + m3 + m4
    pct = total / 4
    results.append((roll, name, total, pct, letter_grade(pct)))

print(f"\n{'Roll':<10}{'Name':<15}{'Total':>8}{'Percent':>10}{'Grade':>7}")
print("-" * 50)
for roll, name, total, pct, grade in results:
    print(f"{roll:<10}{name:<15}{total:>8.1f}{pct:>9.2f}%{grade:>7}")

topper = max(results, key=lambda r: r[3])
lowest = min(results, key=lambda r: r[3])
print(f"\nClass topper: {topper[1]} ({topper[3]:.2f}%)")
print(f"Lowest scorer: {lowest[1]} ({lowest[3]:.2f}%)")

print("\nSubject-wise averages:")
for i in range(4):
    avg = sum(s[2][i] for s in students) / n
    print(f"  Subject {i + 1}: {avg:.2f}")

passed_all = sum(1 for s in students if all(m >= 40 for m in s[2]))
print(f"\nStudents passing all subjects: {passed_all}")

ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
print("\nRanked list:")
for rank, name in enumerate(ranked, start=1):
    print(f"  {rank}. {name}")
