value = input("Enter your lucky number: ").strip()

if value.startswith(("+", "-")):
    digits_part = value[1:]
else:
    digits_part = value

if digits_part.isdigit():
    count = 0
    for _ in digits_part:
        count += 1
    print(f"Valid integer with {count} digits.")
else:
    print("Error: Input is NOT an integer.")
