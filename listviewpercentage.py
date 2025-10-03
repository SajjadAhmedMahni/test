student = {
    "Name": "Ali",
    "Class": 9,
    "RollNo": 12,
    "Subjects": ["English", "Urdu", "Maths", "Chemistry"],
    "Marks": [80, 80, 90, 65]
}

total = sum(student["Marks"])
percentage = total / (len(student["Marks"]) * 100) * 100

result = [student["Name"], student["Class"], student["RollNo"], student["Marks"], total, percentage]

print(result)