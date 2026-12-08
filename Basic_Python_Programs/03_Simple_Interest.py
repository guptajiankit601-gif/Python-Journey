principal = int(input("Enter Principal Amount: "))
rate = int(input("Enter Rate of Interest: "))
time = int(input("Enter Time (Years): "))

simple_interest = (principal*rate*time)/100

total_amount = principal + simple_interest

print("Simple Interest:",simple_interest)
print("Total Amount:",total_amount)
