# Ask for the first number
# The program needs to know the first number the user wants to calculate with.
# Ask for the second number
# Same idea — get the second number.
# Ask for the operation
# This is like asking: “Do you want to add, subtract, multiply, or divide?”
# Do the calculation
# The program looks at the operation and performs it with the two numbers.
# Show the result
# Display the answer to the user.
# Optionally, repeat
# Ask the user if they want to do another calculation, then loop back to step 1.

# “Ask for input” → the program will show a question like “Enter number 1:”
# “Perform operation” → the program will do the math automatically
# “Show result” → prints something like “Result: 15”

last_result = 0

while True:
    try:
        user_input1 = input("Enter your first number or use 'ans' to use last result: ")
        if user_input1 == "ans":
            num1 = last_result
        else:
            num1 = float(user_input1)
        operator = input("Enter operator (+, -, *, /): ")

        user_input2 = input("Enter your second number or use 'ans' to use last result: ")
        if user_input2 == "ans":
            num2 = last_result
        else:
            num2 = float(user_input2)

        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            if num2 == 0:
                print("Error: Cannot divide by zero.")
                continue
            result = num1 / num2
            last_result = result # Saves last result
        else:
            print("Invalid operator.")
            continue

        print("Result: ", result)

        again = input("Do another calculation? (y/n): ")
        if again.lower() != "y":
            break

    except ValueError:
        print("Invalid number. Please enter a vaild number.")



# Very basic explanation:

# while True → starts loop immediately


# input() → asks the user for something

# float() → turns what they typed into a number

# if / elif / else → decision making

# while True → keeps repeating

# try / except → prevents crashing , expects against invalid conversion to float, bad user input
