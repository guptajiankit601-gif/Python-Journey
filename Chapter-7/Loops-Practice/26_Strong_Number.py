n = int(input("Enter the number: "))

original = n
num = abs(n)
total = 0

while num > 0:
    digit = num % 10

    fact = 1
    for i in range(1, digit + 1):
        fact = fact * i

    total = total + fact
    num = num // 10

if original >= 0 and total == original:
    print("Strong Number")
else:
    print("Not a Strong Number")
