# level3.py

# Display calculator menu
print("Simple Calculator")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

# Ask user to choose an operation
choice = input("Choose operation (1-4): ")

# Take two numbers as input and convert them to float
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Check the user's choice

# If user selects addition
if choice == "1":
    print("Result:", num1 + num2)

# If user selects subtraction
elif choice == "2":
    print("Result:", num1 - num2)

# If user selects multiplication
elif choice == "3":
    print("Result:", num1 * num2)

# If user selects division
elif choice == "4":
    
    # Check to avoid division by zero
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Error: Cannot divide by zero")

# If user enters an invalid option
else:
    print("Invalid choice")