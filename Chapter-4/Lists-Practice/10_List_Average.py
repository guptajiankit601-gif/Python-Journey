numbers = [10, 20, 30, 40, 50]

total = 0
count = 0 

for i in range(len(numbers)):
    count += 1
    total += numbers[i]  

average = total / count

print("Average:",average)
