def common_elements(list_a: list, list_b: list) -> list:
    set_b = set(list_b)
    seen = set()
    result = []

    for item in list_a:
        if item in set_b and item not in seen:
            seen.add(item)
            result.append(item)

    return result


if __name__ == "__main__":
    print(common_elements([1, 2, 3, 4, 2], [3, 4, 5, 6]))
