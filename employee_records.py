# 4. Create three lists: employee names, departments, and salaries. 
# Use zip() to display all employee records.

print("Employee Records:\n")

employees = ["Lighter", "Subaru", "Kaneki", "Goku", "Jinwoo"]

departments = ["AI Engineer", "HR", "Finance", "Marketing", "Sales"]

salaries = [50000, 70000, 65000, 55000, 60000]

for employee, department, salary in zip(employees, departments, salaries):
    print(f"Employee: {employee} | Department: {department} | Salary: {salary}")
    