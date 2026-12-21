def sum_and_average(*args: float) -> tuple[float, float]:
    if not args:
        return (0.0, 0.0)
    total = sum(args)
    return (total, total / len(args))


if __name__ == "__main__":
    total_sum, avg = sum_and_average(10, 20, 30)
    print(f"Sum: {total_sum}, Average: {avg}")
