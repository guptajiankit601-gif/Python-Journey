username = input("Enter your username: ")
password = input("Enter your password: ")

if username == "admin" and password == "python123":
    print("Login successful!")
elif(username != "admin" and password != "python123"):
    print("Invalid Credentials")
elif(username != "admin"):
    print("Wrong Username")
else:
    print("Wrong Password")
