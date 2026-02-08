# GOAL:
# - calculator for basic operations (addition, subtraction, multiplication, division)

# FEATURES:
# - sum
# - subtraction
# - multiplication
# - division
# -repeat calculations

# DATA:
# - num 1
# - num 2
# - operator
# - result


# LOGIC:
# while user wants to  continue
#     ask  number
#     ask operator
#     ask number
#     if operator invalid 
#         print error message
#         continue
#     if divided by zero 
#         print error message
#         continue
#     calculate result
#     show result
operators = ['+', '-', '*', '/']

def main():
    while True:
        try:
            num1 = float(input("Enter the first number: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        operator = input("Enter an operator (+, -, *, /): ")
        operator = operator.strip()
        if operator not in operators:
            print("Invalid operator. Please try again.")
            continue
        
        try:
            num2 = float(input("Enter the second number: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if operator == '/' and num2 == 0:
            print("Cannot divide by zero. Please try again.")
            continue
        
        if operator == '+':
            result = num1 + num2
        elif operator == '-':
            result = num1 - num2
        elif operator == '*':
            result = num1 * num2
        elif operator == '/':
            result = num1 / num2
        print(f"The result of {num1} {operator} {num2} is: {result}")
        cont = input("Do you want to perform another calculation? (y/n): ")  
        if cont.lower() != "y":
            break

if __name__ == "__main__":
    main()