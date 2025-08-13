'''
• Accept the following inputs for an employee:
o Name
o EmpID
o Basic Monthly Salary
o Special Allowances (Monthly)
o Bonus Percentage (Annual Bonus as % of Gross Salary)
• Calculate:
o Gross Monthly Salary = Basic Salary + Special Allowances
o Annual Gross Salary = (Gross Monthly Salary × 12) + Bonus
• Output:
o Display the employee details, gross monthly salary, and annual gross salary.
'''
name = input("Enter employee name: ")
emp_id = input("Enter employee ID: ")
basic_salary = float(input("Enter basic monthly salary: "))
special_allowances = float(input("Enter special allowances (monthly): "))
bonus_percentage = float(input("Enter annual bonus percentage (% of gross salary): "))

gross_monthly_salary = basic_salary + special_allowances
annual_gross_salary = (gross_monthly_salary * 12) + (bonus_percentage / 100) * (gross_monthly_salary * 12)

print(" Salary Report")
print("Employee Name  :", name)
print("Employee ID         :", emp_id)
print("Gross Monthly Salary: ", gross_monthly_salary)
print("Annual Gross Salary : ", annual_gross_salary)