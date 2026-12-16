balance = int(input("Enter account balance: "))
amount = int(input("Enter withdrawal amount: "))

if amount <= 0:
    print("Invalid Amount")

elif amount % 100 != 0:
    print("Amount must be a multiple of 100")

elif amount > balance:
    print("Insufficient Balance")

else:
    remaining_balance = balance - amount
    print("Withdrawal Successful")
    print("Remaining Balance:", remaining_balance)
