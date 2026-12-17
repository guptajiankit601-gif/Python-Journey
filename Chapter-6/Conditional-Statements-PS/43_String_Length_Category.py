string = input("Enter a string: ")

if len(string) == 0:
    print("The string is empty.")

elif len(string) <= 5:
    print("The string is too short.")

elif len(string) <= 10:
    print("The string length is acceptable.")

else:
    print("The string is too long.")
