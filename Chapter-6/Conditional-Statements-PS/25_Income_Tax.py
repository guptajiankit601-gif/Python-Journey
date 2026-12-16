income = int(input("Enter your annual income: "))

if income < 0:
    print("Invalid Income")

elif income <= 250000:
    tax = income * 0 / 100

elif income <= 500000:
    tax = income * 5 / 100

elif income <= 1000000:
    tax = income * 10 / 100

else:
    tax = income * 20 / 100

if income >= 0:
    print("Income Tax:", tax)
    print("Remaining Income:", income - tax)
