def find_nth_occurrence(a_list: list, target, occurrence_num: int) -> int:
    if occurrence_num < 1:
        raise ValueError("occurrence_num must be a positive integer.")

    count = 0
    for index, item in enumerate(a_list):
        if item == target:
            count += 1
            if count == occurrence_num:
                return index

    raise ValueError(f"{target!r} occurrence #{occurrence_num} not found in list.")


if __name__ == "__main__":
    items = ["a", "b", "a", "c", "a"]
    print(find_nth_occurrence(items, "a", 1))
    print(find_nth_occurrence(items, "a", 3))
