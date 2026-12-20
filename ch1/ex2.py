first_name = input("Enter your first name: ").strip()
last_name = input("Enter your last name: ").strip()

full_name = f"{first_name} {last_name}"
initials = f"{first_name[0].upper()}.{last_name[0].upper()}."

print(full_name)
print(initials)
