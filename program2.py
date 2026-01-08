# Accept basic salary
basic_salary = float(input("Enter basic salary: "))

# Calculate allowances
hra = 0.20 * basic_salary
da = 0.10 * basic_salary

# Calculate total salary
total_salary = basic_salary + hra + da

# Calculate tax
tax = 0.05 * total_salary

# Calculate net salary
net_salary = total_salary - tax

# Display results
print("Basic Salary:", basic_salary)
print("HRA (20%):", hra)
print("DA (10%):", da)
print("Tax (5%):", tax)
print("Net Salary:", net_salary)
