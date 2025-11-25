# Basic Calculator CLI using calc_logic module
from calc_logic import add, subtract, multiply, divide

def main():
    print("Simple Calculator")
    print("Enter 'exit' to quit.")
    while True:
        user_input = input("Enter expression (e.g., 2 + 3): ").strip()
        if user_input.lower() == "exit":
            print("Goodbye!")
            break
        try:
            parts = user_input.split()
            if len(parts) != 3:
                raise ValueError
            a = float(parts[0])
            op = parts[1]
            b = float(parts[2])
            if op == '+':
                result = add(a, b)
            elif op == '-':
                result = subtract(a, b)
            elif op == '*':
                result = multiply(a, b)
            elif op == '/':
                result = divide(a, b)
                if isinstance(result, str):
                    print(result)
                    continue
            else:
                print("Unsupported operator. Use +, -, *, /.")
                continue
            print(f"Result: {result}")
        except ValueError:
            print("Invalid input format. Use: <number> <operator> <number>")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
