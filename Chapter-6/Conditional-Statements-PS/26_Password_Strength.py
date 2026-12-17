password = input("Enter your password: ")
length = len(password)

if(length < 8):
    print("Weak Password: Password must be at least 8 characters long.")
elif length >= 8 and length <= 11:
    print("Moderate Password: Consider using a longer password for better security.")
else:
    print("Strong Password: Your password is strong.")
