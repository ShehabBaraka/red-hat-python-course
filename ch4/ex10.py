def outer(a: int, b: int):
    return lambda: a + b


if __name__ == "__main__":
    add_fn = outer(4, 6)
    print(add_fn())
