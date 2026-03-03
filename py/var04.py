# 04_conditional_statement
# var04
# bmi_calculator.py

weight = float(input("Enter your weight (kg): "))
height = float(input("Enter your height (m): "))

# Calculate BMI
bmi = weight / (height ** 2)

print(f"Your BMI is: {bmi:.2f}")

# Categorize BMI
if bmi < 18.5:
    category = "Underweight"
elif bmi < 24.9:
    category = "Normal weight"
elif bmi < 29.9:
    category = "Overweight"
else:
    category = "Obesity"

print("Category:", category)
