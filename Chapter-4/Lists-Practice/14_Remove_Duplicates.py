numbers = [10, 20, 10, 30, 20, 40, 30]

unique_list = []

for i in numbers:
    if i not in unique_list:
        unique_list.append(i)

print("Original List:", numbers)
print("Unique List:", unique_list)
