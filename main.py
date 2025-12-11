def calculator():
    while True:
        try:
            num1 = float(input("Enter first number: "))
            op = input("Enter operation (+, -, *, /) or 'q' to quit: ").strip()
            if op.lower() == 'q':
                print("Exiting calculator.")
                break
            num2 = float(input("Enter second number: "))

            if op == '+':
                result = num1 + num2
            elif op == '-':
                result = num1 - num2
            elif op == '*':
                result = num1 * num2
            elif op == '/':
                if num2 == 0:
                    print("Cannot divide by zero!")
                    continue
                result = num1 / num2
            else:
                print("Invalid operation!")
                continue

            print(f"Result: {result}\n")

        except ValueError:
            print("Please enter valid numbers.\n")

if __name__ == "__main__":
    calculator()
