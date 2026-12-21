freq = {}

while True:
    line = input("Enter a line of text (or 'end' to finish): ").strip()
    if line.lower() == "end":
        break
    for word in line.split():
        freq[word] = freq.get(word, 0) + 1

by_word = sorted(freq.items(), key=lambda item: item[0])
by_count = sorted(freq.items(), key=lambda item: (-item[1], item[0]))

print("Sorted by word:")
for word, count in by_word:
    print(f"{word}: {count}")

print("Sorted by frequency:")
for word, count in by_count:
    print(f"{word}: {count}")
