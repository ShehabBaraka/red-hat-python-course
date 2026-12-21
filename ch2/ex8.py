first = int(input("Enter first integer: "))
second = int(input("Enter second integer: "))

start = min(first, second)
end = max(first, second)

total = 0
for num in range(start, end + 1):
    total += num

print(total)
