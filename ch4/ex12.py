def boost_dict_values(delta: float, data: dict) -> None:
    for key in data:
        data[key] += delta


if __name__ == "__main__":
    scores = {"math": 10, "python": 20, "linux": 15}
    boost_dict_values(5, scores)
    print(scores)
