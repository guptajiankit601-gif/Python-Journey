total_seconds = int(input("Enter total Seconds: "))

# Calculate Hours
hours = total_seconds // 3600

# Calculate Remaining Seconds
remaining_seconds = total_seconds % 3600

# Calculate Minutes
minutes = remaining_seconds // 60

# Calculate Final Remaining Seconds
seconds = remaining_seconds % 60    

print("Hours:", hours)
print("Minutes:", minutes)
print("Seconds:", seconds)
