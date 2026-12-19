n = int(input("Enter the number: "))

if n == 0:
    print("No numbers entered")
else:
    largest = n

    while n != 0:
        if n > largest:
            largest = n

        n = int(input("Enter the number: "))

    print("Largest Number:", largest)
