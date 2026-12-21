digit_words = {
    "0": "zero",
    "1": "one",
    "2": "two",
    "3": "three",
    "4": "four",
    "5": "five",
    "6": "six",
    "7": "seven",
    "8": "eight",
    "9": "nine",
}

number_str = input("Enter a number: ").strip()
words = [digit_words[ch] for ch in number_str if ch in digit_words]
print(" ".join(words))
