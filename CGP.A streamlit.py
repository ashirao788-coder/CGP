def GPA(marks):
    if marks >= 85:
        return 4.0
    elif marks >= 80:
        return 3.7
    elif marks >= 75:
        return 3.3
    elif marks >= 70:
        return 3.0
    elif marks >= 65:
        return 2.7
    elif marks >= 60:
        return 2.3
    elif marks >= 55:
        return 2.0
    else:
        return 0.0


subjects = int(input("Enter number of subjects: "))
total_gpa = 0

for i in range(subjects):
    marks = float(input(f"Enter marks of subject {i+1}: "))
    gpa = GPA(marks)
    total_gpa += gpa

cgpa = total_gpa / subjects
print("Your CGPA is:", round(cgpa, 2))