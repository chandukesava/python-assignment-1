
# STEP 1: Get inputs
annual_salary = float(input("Enter your annual salary: "))
portion_saved = float(input("Enter the percent of your salary to save, as a decimal: "))
total_cost = float(input("Enter the cost of your dream home: "))

# STEP 2: Calculate down payment (25% of total cost)
down_payment = 0.25 * total_cost

# STEP 3: Initialize savings
current_savings = 0.0
monthly_salary = annual_salary / 12  # Monthly income
monthly_saving = portion_saved * monthly_salary  # Monthly savings
r = 0.04 / 12  # Monthly return rate (4% annual)

# STEP 4: Calculate months needed
months = 0
while current_savings < down_payment:
    # Each month: Add savings + investment return
    current_savings += monthly_saving + (current_savings * r)
    months += 1
# STEP 5: Print result
print(f"Number of months: {months}")