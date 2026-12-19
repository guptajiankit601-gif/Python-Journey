n = int(input("Enter the number: "))

num = abs(n)
count = 0

if num == 0:
    count = 1

while(num > 0):
    num = num // 10
    count += 1

print("Total Count is:", count)
