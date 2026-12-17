pin = int(input("Enter your 4-digit ATM PIN: "))
correct_pin = 1234

if pin< 1000 or pin > 9999:
    print("Invalid PIN: Please enter a 4-digit PIN.")
elif pin == correct_pin:
    print("Correct PIN: Access granted.")
else:
    print("Incorrect PIN: Access denied.")
