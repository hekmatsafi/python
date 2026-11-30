# Define custom exception for invalid operations
class InvalidOperationError(Exception):
    """Raised when an unsupported operator is provided."""
    pass


def get_number(prompt):
    """Ask the user for a numeric value with validation."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("⚠️  Invalid input! Please enter a valid number.")


def calculate(num1, num2, operator):
    """Perform the calculation based on the operator."""
    if operator == '+':
        return num1 + num2
    elif operator == '-':
        return num1 - num2
    elif operator == '*':
        return num1 * num2
    elif operator == '/':
        if num2 == 0:
            raise ZeroDivisionError("Cannot divide by zero!")
        return num1 / num2
    else:
        raise InvalidOperationError(f"Unsupported operator: '{operator}'")


def main():
    print("🧮 Simple Calculator (type 'q' at operator prompt to quit)\n")

    while True:
        try:
            # Ask for the two numeric values
            num1 = get_number("Enter first number: ")
            num2 = get_number("Enter second number: ")

            # Ask for the operation
            operator = input("Enter operation (+, -, *, /) or 'q' to quit: ").strip()

            # Exit option
            if operator.lower() == 'q':
                print("👋 Goodbye!")
                break

            # Perform calculation
            result = calculate(num1, num2, operator)
            print(f"✅ Result: {num1} {operator} {num2} = {result}")

        except ZeroDivisionError as e:
            print(f"❌ Math Error: {e}")

        except InvalidOperationError as e:
            print(f"❌ Operation Error: {e}")

        except Exception as e:
            print(f"❌ Unexpected error: {e}")

        finally:
            # Always runs after each attempt
            print("🔁 Calculation attempt completed.\n")


if _name_ == "_main_":
    main()