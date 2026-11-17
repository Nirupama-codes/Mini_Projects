print("=" * 40)
print(" STUDENT GRADE MANAGEMENT SYSTEM ")
print("=" * 40)

# Student Details
name = input("Enter Student Name: ")
roll_no = input("Enter Roll Number: ")

# Subjects
subjects = ["ENGLISH", "MATHS", "SCIENCE", "HINDI", "SOCIAL SCIENCE"]

marks = []

# Taking Marks
for subject in subjects:
    mark = int(input(f"ENTER {subject} MARKS: "))
    marks.append(mark)

# Calculate total and percentage
total_marks = sum(marks)
percentage = total_marks / 5

# Calculate Grade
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
else:
    grade = "F"

# Pass or Fail
if all(mark >= 33 for mark in marks):
    result = "PASS"
else:
    result = "FAIL"

# Display Result
print("\n" + "=" * 40)
print(" STUDENT GRADE REPORT ")
print("=" * 40)
print("Student Name:", name)
print("Roll Number:", roll_no)
print("Total Marks:", total_marks)
print("Percentage:", percentage,"%")
print("Grade:", grade)
print("Result:", result)
print("=" * 40)
