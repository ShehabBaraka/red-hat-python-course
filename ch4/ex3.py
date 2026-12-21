def sum_args(*args: float) -> float:
    return sum(args)


if __name__ == "__main__":
    print(sum_args(10, 20, 30))
    print(sum_args(2.5, 4.5))
