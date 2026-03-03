# 03_io_validation
# var03

name = input("Enter your name: ")
height = float(input("Enter your height (feet): "))

# Input validation for age
while True:
    try:
        age = int(input("Enter your age: "))
        if age > 0:
            break
        else:
            print("Age must be positive!")
    except ValueError:
        print("Please enter a valid number!")

# Output
print(f"Hello, {name}!")
print(f"You are {age} years old and {height} feet tall.")
