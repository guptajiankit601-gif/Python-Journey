string = input("Enter a string: ")

has_upper = False
has_lower = False

for char in string:
    if char.isupper():
        has_upper = True
    elif char.islower():
        has_lower = True

if has_upper and has_lower:
    print("Mixed Case")

elif has_upper:
    print("Uppercase Only")

elif has_lower:
    print("Lowercase Only")

else:
    print("No Letters")
