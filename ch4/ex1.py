def get_positive_integer() -> int:
    raw = input("Enter a positive integer: ").strip()
    if not raw.isdigit():
        return 0
    value = int(raw)
    return value if value > 0 else 0


if __name__ == "__main__":
    number = get_positive_integer()
    if number == 0:
        print("Error: Please enter a valid positive integer.")
    else:
        print(f"Valid number: {number}")
