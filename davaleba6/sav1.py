total = 0
while True:
    number = float(input("enter a number (0 to stop): "))

    if number == 0:
        break

    if number > 0:
        total += number
print("sum:", total)