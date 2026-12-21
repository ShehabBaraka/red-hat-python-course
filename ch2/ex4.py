start = int(input("Enter first integer: "))
end = int(input("Enter second integer: "))

if start > end:
    start, end = end, start

total = 0
for num in range(start, end + 1):
    total += num

print(total)
