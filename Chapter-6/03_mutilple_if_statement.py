age = int(input("Enter your age: "))

if(age % 2 == 0):
    print("age is even")
if(age>=18):
    print("You are above the consent")
elif(age<0):
    print("You are entering an negative invalid age")
elif(age == 0):
    print("You are entering 0 which is not a valid age")
else:
    print("You are below the consent")

print("End of program")
