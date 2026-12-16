def inch_to_cm(inches):
    return inches * 2.54

n = int(input("Enter length in inches: "))
print(f"The length in centimeters is: {inch_to_cm(n)}")
