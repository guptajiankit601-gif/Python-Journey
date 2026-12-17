string = input("Enter a string: ")

if string[0].islower():
    print("The first character is a lowercase letter.")
elif string[0].isupper():
    print("The first character is an uppercase letter.")
elif string[0].isdigit():
    print("The first character is a digit.")
else:
    print("The first character is a special character.")
