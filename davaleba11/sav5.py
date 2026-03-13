numbers = [10, 20, 5, 8, 30, 15, 25, 7, 40, 12]
avg = sum(numbers)/ len(numbers)
for x in numbers:
    if x > avg:
        print(x)