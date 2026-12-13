char = input("Enter a single character: ")

if(len(char) != 1 or not char.isalpha()):
    print("Invalid Input")
elif(char.lower() in "aeiou"):
    print("Vowel")
else:
    print("Consonant")
