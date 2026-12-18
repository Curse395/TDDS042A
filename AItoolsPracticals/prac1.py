# Calculate simple interest using principal, annual rate, and time in years.
principal = float(input("Enter the principal amount: "))
rate = float(input("Enter the annual rate of interest (%): "))
time = float(input("Enter the time in years: "))

# Formula: simple interest = (principal * rate * time) / 100
simple_interest = (principal * rate * time) / 100

# Add the interest to the principal to get the final amount.
total_amount = principal + simple_interest

# Display both values rounded to two decimal places.
print(f"Simple interest: {simple_interest:.2f}")
print(f"Total amount: {total_amount:.2f}")