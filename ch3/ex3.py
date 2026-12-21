unique_numbers = set()
duplicates_skipped = 0

while True:
    user_input = input("Enter a number (or 'end' to finish): ").strip()
    if user_input.lower() == "end":
        break

    number = float(user_input)
    if number in unique_numbers:
        duplicates_skipped += 1
    else:
        unique_numbers.add(number)

print(unique_numbers)
print(duplicates_skipped)
