def outer():
    def inner(a: int, b: int) -> int:
        return a + b
    return inner


if __name__ == "__main__":
    add_fn = outer()
    print(add_fn(4, 6))
