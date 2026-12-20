text = input("Enter a string: ")

ends_with_period = text.endswith(".")
is_alpha = text.isalpha()
has_x = "x" in text
replaced = text.replace("e", "E")

print(ends_with_period)
print(is_alpha)
print(has_x)
print(replaced)
