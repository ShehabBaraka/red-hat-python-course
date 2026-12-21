value = input("Enter your lucky number: ").strip()

if value.startswith(("+", "-")):
    digits_part = value[1:]
else:
    digits_part = value

if digits_part.isdigit():
    print("Valid integer.")
else:
    print("Error: Input is NOT an integer.")
    