low = int(input("Enter lower limit: "))
high = int(input("Enter higher limit: "))
step = int(input("Enter step: "))

if step <= 0:
    print("Step must be a positive integer.")
else:
    for num in range(low, high + 1, step):
        print(num, end=" ")
    print()
