numbers = [10, 15, 20, 25, 30, 35]

evenCount = 0
oddCount = 0

for i in numbers:
    if(i&1):
        oddCount += 1
    else:
        evenCount += 1

print("Even numbers:",evenCount)
print("Odd numbers:",oddCount)
