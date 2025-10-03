marks = int(input("Enter you marks"));

if marks >= 70 and marks <= 69:
    print("Grade: A+");
elif marks > 70 and marks <= 80:
    print("Grade: A+")
if marks >= 60 and marks <= 59:
    print("Grade: A+")
elif marks > 70 and marks <= 80:
    print("Grade: A");

if marks >= 50 and marks <= 49:
    print("Grade: A+")
elif marks > 70 and marks <= 80:
    print("Grade: B");

if marks >= 40 and marks <= 39:
    print("Grade: A+")
elif marks > 70 and marks <= 80:
    print("Grade: C");

if marks >= 33 and marks <=33:
    print("Grade: A+")

elif marks > 70 and marks <= 80:
    print("Grade: D");

elif marks >100 or marks < 0:
    print("invalid Input");

else:
    print("FAIL");
