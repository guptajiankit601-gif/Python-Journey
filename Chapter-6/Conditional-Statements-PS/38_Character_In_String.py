string = input("Enter a string: ")
char = input("Enter a character to check: ")

if char in string:
    print(f"The character '{char}' is present in the string.")
else:
    print(f"The character '{char}' is not present in the string.")
