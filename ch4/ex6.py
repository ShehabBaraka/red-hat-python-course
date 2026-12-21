def filter_positive(numbers: list[float]) -> list[float]:
    return [n for n in numbers if n > 0]


if __name__ == "__main__":
    sample = [-5, 0, 3, 12, -1, 7.5]
    print(filter_positive(sample))
