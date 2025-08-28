# Ask the user for two numbers
num1 = input("Enter first number: ")
num2 = input("Enter second number: ")

# Change the input from text to numbers
num1 = float(num1)
num2 = float(num2)

# Ask the user for the operation
operation = input("Choose an operation (+, -, *, /): ")

# Do the math based on the operation
if operation == "+":
    result = num1 + num2
elif operation == "-":
    result = num1 - num2
elif operation == "*":
    result = num1 * num2
elif operation == "/":
    result = num1 / num2
else:
    result = "Invalid operation"

# Show the answer
print("Answer:", result)
