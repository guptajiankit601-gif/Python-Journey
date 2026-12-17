char = input("Enter a character: ")

if(char.islower()):
    print("The character is a lowercase letter.")
elif(char.isupper()):
    print("The character is an uppercase letter.")
elif(char.isdigit()):
    print("The character is a digit.")
else:
    print("The character is a special character.")
