
# Program to calculate new salary of 5 employees
# and display the result in a table

employees = []

for i in range(1, 6):
    salary = float(input("Enter salary of employee {}: ".format(i)))
    new_salary = salary * 1.15

    employees.append([i, salary, new_salary])

# Display table
print("\n{:<15} {:<20} {:<20}".format(
    "Employee No.", "Old Salary", "New Salary"))

print("-" * 55)

for emp in employees:
    print("{:<15} {:<20.2f} {:<20.2f}".format(
        emp[0], emp[1], emp[2]))
