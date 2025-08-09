# Simple Calculator Program
# Performs basic arithmetic operations on two numbers

def calculator():
    print("Simple Calculator")
    print("Operations available: +, -, *, /")
    
    try:
        # Get user input
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        operation = input("Enter operation (+, -, *, /): ")
        
        # Perform calculation
        if operation == '+':
            result = num1 + num2
        elif operation == '-':
            result = num1 - num2
        elif operation == '*':
            result = num1 * num2
        elif operation == '/':
            if num2 == 0:
                print("Error: Division by zero is not allowed!")
                return
            result = num1 / num2
        else:
            print("Invalid operation! Please use +, -, *, or /")
            return
        
        # Display result
        print(f"{num1} {operation} {num2} = {result}")
    
    except ValueError:
        print("Invalid input! Please enter valid numbers.")

# Run the calculator
if __name__ == "__main__":
    calculator()
