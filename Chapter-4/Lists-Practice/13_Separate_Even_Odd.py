numbers = [10, 15, 20, 25, 30, 35, 40]

even_list = []
odd_list = []

for i in numbers:
    if i % 2 == 0:
        even_list.append(i)
    else:
        odd_list.append(i)

print("Even List:", even_list)
print("Odd List:", odd_list)
