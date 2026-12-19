n = int(input("Enter the number: "))

num = abs(n)

if num == 0:
    firstDigit = 0
    lastDigit = 0
else:
    lastDigit = num % 10

    while(num >= 10):
        num = num // 10

    firstDigit = num

print("First Digit:",firstDigit)
print("Last Digit:",lastDigit)
