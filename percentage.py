student = {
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

for key, value in student.items():
    print(key, " = ", value)


total_marks = sum(student["Marks"])
print("Total Marks =", total_marks)


percentage = total_marks / (len(student["Marks"]) * 100) * 100
print("Percentage =", percentage, "%")