students_data = {
    "shahzaib":     [80, 75, 90, 85, 88],
    "waqar":   [78, 82, 85, 80, 79],
    "shahzad":   [60, 65, 70, 68, 72],
    "vakkas":  [50, 55, 60, 58, 62],
    "Sajjad":  [90, 88, 92, 94, 91]
}

subjects = ["English", "Urdu", "Science", "Math", "Physics"]


results = {}


for student, marks in students_data.items():
    total = sum(marks)
    percentage = total / (len(marks) * 100) * 100

    if percentage >= 80:
        grade = "A+"
    elif percentage >= 70:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 50:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    results[student] = {
        "marks": marks,
        "total": total,
        "percentage": percentage,
        "grade": grade
    }


ranking = sorted(results.items(), key=lambda x: x[1]["total"], reverse=True)


print("\n===== Student Results (Top 3 Positions) =====")
position = 1
for student, details in ranking:
    if position > 3:  
        break
    print(f"\n Position {position}: {student}")
    for i, subject in enumerate(subjects):
        print(f"  {subject}: {details['marks'][i]}")
    print(f"  Total Marks: {details['total']}")
    print(f"  Percentage: {details['percentage']:.2f}%")
    print(f"  Grade: {details['grade']}")
    position += 1