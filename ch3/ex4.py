unique_words = set()

while True:
    line = input("Enter a line of text (or 'end' to finish): ").strip()
    if line.lower() == "end":
        break
    words = line.split()
    unique_words.update(words)

sorted_words = sorted(unique_words)
print(sorted_words)
print(len(sorted_words))
