sentence = input("Enter a sentence: ")

if sentence:
    first_char = sentence[0]
    last_char = sentence[-1]

    print(f"First: '{first_char}' -> {sentence.count(first_char)}")
    print(f"Last: '{last_char}' -> {sentence.count(last_char)}")
else:
    print("Empty sentence.")
