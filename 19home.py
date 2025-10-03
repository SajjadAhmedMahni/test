tudent = {
    "Name": "ALi",
    "Class": 9,
    "RollNo": 12,
    "subjects": ["English", "Urdu", "Maths", "chemistry"],
    "Marks": [80, 80, 90, 70],
    "GameRating": {
        "Football": 9,
        "Cricket": 10,
    },
}

def calPercentage(marks):
    obtainmarks = 0
    for mark in marks:
        obtainmarks += mark
    TotalMarks = len(marks) * 100
    return (obtainmarks / TotalMarks) * 100

# Use the function with student's marks
result = calPercentage(student["Marks"])

# Print details
for key, value in student.items():
    print(key, " = ", value)

print("Total Marks =", sum(student["Marks"]))
print("Percentage =", result, "%")