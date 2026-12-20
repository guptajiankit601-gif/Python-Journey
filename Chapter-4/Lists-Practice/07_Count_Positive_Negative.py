numbers = [10, -5, 0, 20, -8, 0, 15]

count = [0, 0, 0]  # Positive, Negative, Zero

for i in numbers:
    if i > 0:
        count[0] += 1
    elif i < 0:
        count[1] += 1
    else:
        count[2] += 1

print(count)
