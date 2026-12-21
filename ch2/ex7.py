for row in range(0, 50, 10):
    line = " ".join(f"{n:2d}" for n in range(row, row + 10))
    print(line)
