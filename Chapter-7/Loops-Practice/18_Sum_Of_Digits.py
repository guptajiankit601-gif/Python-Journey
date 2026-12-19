n = int(input("Enter the number: "))

num = abs(n)
sum = 0

while(num != 0):
    digit = num % 10
    sum = sum + digit
    num = num // 10

print("Total Sum is:", sum)
