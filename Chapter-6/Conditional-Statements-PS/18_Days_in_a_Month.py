month = int(input("Enter month number (1-12): "))
year = int(input("Enter year: "))

if(month < 1 or month > 12):
    print("Invalid Month")

elif(month == 2):
    if(year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)):
        print("29 Days")
    else:
        print("28 Days")

elif(month == 4 or month == 6 or month == 9 or month == 11):
    print("30 Days")

else:
    print("31 Days")
