numbers = []

while True:
    user_input = input("Enter a number (or 'end' to finish): ").strip()
    if user_input.lower() == "end":
        break
    numbers.append(float(user_input))

print(numbers)
print(sum(numbers))
