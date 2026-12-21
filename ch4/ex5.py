def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float | None:
    if b == 0:
        return None
    return a / b


def main() -> None:
    while True:
        print("\n1. Add\n2. Subtract\n3. Multiply\n4. Divide\n5. Quit")
        choice = input("Choose an option: ").strip()

        if choice == "5":
            break

        if choice not in {"1", "2", "3", "4"}:
            print("Invalid choice.")
            continue

        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if choice == "1":
            print("Result:", add(a, b))
        elif choice == "2":
            print("Result:", subtract(a, b))
        elif choice == "3":
            print("Result:", multiply(a, b))
        elif choice == "4":
            result = divide(a, b)
            if result is None:
                print("Error: Cannot divide by zero.")
            else:
                print("Result:", result)


if __name__ == "__main__":
    main()
