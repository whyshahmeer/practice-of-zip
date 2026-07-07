# Q.1 Create two lists: student names and marks. 
# Use zip() to display each student's name with marks.

print("Student Names and Marks:\n")

students = ["Lighter", "Subaru", "Kaneki", "Goku", "Jinwoo"]

marks = [90, 85, 78, 95, 88]

for student, mark in zip(students, marks):
    print(f"Student: {student} | Marks: {mark}")
    