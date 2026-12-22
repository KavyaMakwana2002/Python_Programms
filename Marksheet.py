
print('====STUDENT-MARKSHEET====')

name = input("Enter Student Name: ")
roll_no = input("Enter Roll Number: ")

subject_1 = float(input("Enter Subject 1 Marks: "))
subject_2 = float(input("Enter Subject 2 Marks: "))
subject_3 = float(input("Enter Subject 3 Marks: "))
subject_4 = float(input("Enter Subject 4 Marks: "))
subject_5 = float(input("Enter Subject 5 Marks: "))

total = subject_1 + subject_2 + subject_3 + subject_4 + subject_5

percentage = total / 500 * 100

if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
elif percentage >= 35:
    grade = "E"
else:
    grade = "Fail"

print("Student Name:", name)
print("Roll Number:", roll_no)
print("Subject 1:", subject_1)
print("Subject 2:", subject_2)
print("Subject 3:", subject_3)
print("Subject 4:", subject_4)
print("Subject 5:", subject_5)
print("Total Marks:", total, "/ 500")
print("Percentage:", percentage, "%")
print("Grade:", grade)
