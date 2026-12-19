n = int(input("Enter the number: "))

num = abs(n)
prod = 1

if num == 0:
    prod = 0
    
while(num != 0):
    digit = num % 10
    prod = prod * digit
    num = num // 10

print("Total Product is:", prod)
