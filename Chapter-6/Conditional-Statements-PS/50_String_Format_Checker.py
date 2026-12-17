string = input("Enter a string: ")

if string.isupper():
    print("Uppercase")

elif string.islower():
    print("Lowercase")

elif string.isdigit():
    print("Numeric")

elif string.isalnum():
    print("Alphanumeric")

else:
    print("Special/Mixed Characters")
