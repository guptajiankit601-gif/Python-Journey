numbers = [12, 45, 23, 67, 34]

smallest = numbers[0]

for i in numbers:
    if(i < smallest):
        smallest = i

print("Smallest number is:",smallest)
