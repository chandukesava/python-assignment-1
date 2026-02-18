
# STEP 1: Get all inputs
annual_salary = float(input("Enter your starting annual salary: "))
portion_saved = float(input("Enter the percent of your salary to save, as a decimal: "))
total_cost = float(input("Enter the cost of your dream home: "))
semi_annual_raise = float(input("Enter the semi-annual raise, as a decimal: "))

# STEP 2: Calculate down payment needed
down_payment = 0.25 * total_cost

# STEP 3: Initialize variables
current_savings = 0.0
monthly_salary = annual_salary / 12  # Current monthly salary
monthly_saving = portion_saved * monthly_salary
r = 0.04 / 12  # Monthly return rate
months = 0

# STEP 4: Simulate month-by-month savings
while current_savings < down_payment:
    # Add monthly savings + investment return
    current_savings += monthly_saving + (current_savings * r)
    months += 1
    
    # Apply semi-annual raise every 6 months
    if months % 6 == 0:
        annual_salary += annual_salary * semi_annual_raise
        monthly_salary = annual_salary / 12
        monthly_saving = portion_saved * monthly_salary

# STEP 5: Print result
print(f"Number of months: {months}")