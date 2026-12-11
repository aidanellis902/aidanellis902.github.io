name = input("Enter your first, middle, and last names: ")
name_parts = name.split()

initials = [part[0] for part in name_parts]
print(". ".join(initials) + ".")