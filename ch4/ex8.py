def outer(a: int, b: int):
    def inner() -> int:
        return a + b
    return inner


if __name__ == "__main__":
    add_fn = outer(4, 6)
    print(add_fn())
