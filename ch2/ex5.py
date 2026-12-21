parts = input("Enter numbers separated by spaces: ").split()
positives = []

for item in parts:
    num = float(item)
    if num > 0:
        positives.append(item)

print(" ".join(positives))
