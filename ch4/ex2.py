def max_length(items: list[str]) -> int:
    if not items:
        return 0
    return max(len(text) for text in items)


if __name__ == "__main__":
    lines = ["hi", "Python", "Red Hat", "AD141"]
    width = max_length(lines)
    for line in lines:
        print(line.rjust(width))
