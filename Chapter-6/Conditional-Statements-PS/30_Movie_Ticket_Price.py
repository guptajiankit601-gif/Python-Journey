age = int(input("Enter your age: "))

if age < 0:
    print("Invalid Age: Age cannot be negative.")
elif age < 5:
    ticket_price = 0
elif age >= 5 and age <= 17:
    ticket_price = 100
elif age >= 18 and age <= 59:
    ticket_price = 200
else:
    ticket_price = 150

print("Movie Ticket Price:", ticket_price)  
