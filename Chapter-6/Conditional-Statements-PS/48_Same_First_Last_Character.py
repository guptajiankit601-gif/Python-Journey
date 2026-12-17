string = input("Enter a string: ") 

if len(string) == 0:
    print("Empty String")
elif string[0] == string[-1]:
    print("Same characters")
else:
    print("Different characters")
