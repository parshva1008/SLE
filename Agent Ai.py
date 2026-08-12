import datetime


def greet_user():
    return "Hello! I am your Simple AI Agent. How can I help you?"


def get_current_datetime():
    return datetime.datetime.now()


def perform_arithmetic(operation, num1, num2):
    if operation == "add":
        return num1 + num2
    elif operation == "subtract":
        return num1 - num2
    elif operation == "multiply":
        return num1 * num2
    elif operation == "divide":
        if num2 != 0:
            return num1 / num2
        else:
            return "Cannot divide by zero."
    else:
        return "Invalid operation."


def main():
    print("=" * 50)
    print("        🤖 SIMPLE AI AGENT")
    print("=" * 50)
    print(greet_user())

    while True:
        print("\n---------- MENU ----------")
        print("[1] Date and Time")
        print("[2] Calculator")
        print("[3] Exit")
        print("--------------------------")

        choice = input("👉 Enter your choice: ")

        if choice == "1":
            current_datetime = get_current_datetime()
            print("\n🤖 AI Agent:")
            print("Today's date and time is:")
            print(current_datetime.strftime("%d-%m-%Y %I:%M:%S %p"))

        elif choice == "2":
            print("\n🧮 CALCULATOR")
            print("Available operations:")
            print("add")
            print("subtract")
            print("multiply")
            print("divide")

            operation = input("\nEnter operation: ").lower()

            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            result = perform_arithmetic(operation, num1, num2)

            print("\n🤖 AI Agent:")
            print(f"Calculation Result = {result}")

        elif choice == "3":
            print("\n🤖 AI Agent: Goodbye!")
            print("Thank you for using the Simple AI Agent.")
            break

        else:
            print("\n❌ Invalid choice!")
            print("Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()