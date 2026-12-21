def positive(*args: float, num: float = 0) -> int:
    return sum(1 for value in args if value > num)


if __name__ == "__main__":
    print(positive(5, -10, 10, -20, 30, num=0))
