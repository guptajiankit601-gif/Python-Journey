def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9
    

f = int(input("Enter temp in Fahrenheit: "))
c = fahrenheit_to_celsius(f)
print(f"The temperature in Celsius is: {round(c, 2)}")
