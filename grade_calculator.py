"""
module1_assignment.py

Module 1 Assignment:
- Store student grades in a dictionary
- Compute average per student
- Convert averages to letter grades with if/elif/else
- Find the top performer
- Compute class average
- Count how many students passed (C or better)
- Use both for and while loops
"""

# --------- 1. Data (dict of name -> list of grades) -----------
student_grades = {
    "Alice":    [85, 90, 78],
    "Bob":  [92, 88, 95],
    "Charlie": [75, 80, 82],
}

# --------- 2. Helper: average of a list (uses a for loop) -----------
def average(numbers):
    total = 0
    for n in numbers:
        total = total + n
    return total / len(numbers)

# ---------- 3. Averages (dict of name -> average) -----------
student_averages = {}
for name, grades in student_grades.items():
    student_averages[name] = average(grades)

# ---------- 4. Letter Grades (dict of name -> letter) using if/elif/else ---------
def letter_from_score(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"
    
student_letter_grades = {}
for name, avg in student_averages.items():
    student_letter_grades[name] = letter_from_score(avg)


# ---------- 5. Top Performer (loop + conditional) -----------
top_student = None
top_average = -1
for name, avg in student_averages.items():
    if avg > top_average:
        top_average = avg
        top_student = name

# ---------- 6. Class Stats ------------
# class average = average of all student averages
class_average = average(list(student_averages.values()))

# passing count (C or better) - uses a while loop (and an if inside of it)
letters_list = list(student_letter_grades.values())
i = 0
passing_count = 0
while i < len(letters_list):
    letter = letters_list[i]
    if letter == "A" or letter == "B" or letter == "C":
        passing_count = passing_count + 1
    i = i + 1

# ------------ 7. Output --------------
print("==== GRADE REPORT ====")
for name in sorted(student_grades.keys()):
    avg = student_averages[name]
    letter = student_letter_grades[name]
    print(f"{name}: average = {avg:.2f}, letter = {letter}")

print("-" * 40)
print(f"Top performer: {top_student} ({top_average:.2f})")
print(f"Class average: {class_average:.2f}")
print(f"Passed (C or better): {passing_count}")
print("=" * 40)
