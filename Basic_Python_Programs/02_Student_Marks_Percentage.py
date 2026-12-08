physics = int(input("Enter Physics Marks: "))
chemistry = int(input("Enter Chemistry Marks: "))
maths = int(input("Enter Maths Marks: "))
english = int(input("Enter English Marks: "))
computer = int(input("Enter Computer Marks: "))

obtained_Marks = physics+chemistry+maths+english+computer
total_percentage = (obtained_Marks * 100) / 500

print("\nTotal Marks is =",obtained_Marks)
print("Total Percentage is =",total_percentage,"%")
