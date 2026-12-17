username = input("Enter a username: ")

if len(username) < 5:
    print("Username too short.")
elif len(username) <= 12:
    print("Username is valid.")
else:
    print("Username too long.")
