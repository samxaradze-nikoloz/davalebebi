number = int(input("enter a number: "))
number = abs(number)
count = 0
while number > 0:
    number //= 10
    count += 1
print("number of digits:", count)