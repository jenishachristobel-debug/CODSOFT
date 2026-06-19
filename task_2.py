# Simple Calculator using while loop
while True:
    print("\n--- Simple Calculator ---")
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    print("\nChoose Operation")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        result = num1 + num2
        print("Result =", result)
    elif choice == 2:
        result = num1 - num2
        print("Result =", result)
    elif choice == 3:
        result = num1 * num2
        print("Result =", result)
    elif choice == 4:
        if num2 != 0:
            result = num1 / num2
            print("Result =", result)
        else:
            print("Cannot divide by zero")
    elif choice == 5:
        print("Calculator closed")
        break
    else:
        print("Invalid operation")
