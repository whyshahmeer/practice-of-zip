# Q5. Create two lists: subjects and obtained marks. 
# Use zip() to calculate and display the total obtained marks

print("Subjects and Obtained Marks:\n")

subjects = ["DSA", "AI", "OOP", "PYTHON", "Computer Network"]

marks = [85, 90, 78, 88, 95]

total_marks = 0

for subject, mark in zip(subjects, marks):
    print(f"Subject: {subject} | Marks: {mark}")
    total_marks += mark

print(f"\nTotal Obtained Marks: {total_marks}")