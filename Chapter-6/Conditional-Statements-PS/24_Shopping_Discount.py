amount = int(input("Enter shopping amount: "))

if amount < 0:
    print("Invalid Amount")

elif amount >= 5000:
    discount = amount * 20 / 100

elif amount >= 3000:
    discount = amount * 10 / 100

elif amount >= 1000:
    discount = amount * 5 / 100

else:
    discount = 0

if amount >= 0:
    final_amount = amount - discount
    print("Discount:", discount)
    print("Final Amount:", final_amount)
