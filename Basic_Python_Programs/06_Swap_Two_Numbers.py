# Taking two numbers as input.
a = int(input("Enter First Number: "))
b = int(input("Enter Second Number: "))

print("Before Swapping: \na =",a,"\nb =",b)

a = a+b
b = a-b
a = a-b

# a,b = b,a

print("After Swapping: \na =",a,"\nb =",b)
