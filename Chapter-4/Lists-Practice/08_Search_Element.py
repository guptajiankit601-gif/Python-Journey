numbers = [10, 20, 30, 40, 50]
target = 30

found = False
for i in numbers:
    if(i == target):
        found = True
        break

if found :
    print("Element Found")
else:
    print("Element not found!")
