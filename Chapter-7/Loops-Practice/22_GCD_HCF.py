a = int(input("Enter the number: "))
b = int(input("Enter the number: "))

a = abs(a)
b = abs(b)

smaller = min(a,b)

gcd = 0
for i in range(1,smaller+1):
    if(a%i == 0 and b%i == 0):
        gcd = i

print("GCD is:",gcd)
