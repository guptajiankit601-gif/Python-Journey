a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if(a == b and b == c):
    print("All numbers are equal")
elif(a == b or b == c or a == c):
    print("Exactly two are equal")
else:
    print("All three are different")
