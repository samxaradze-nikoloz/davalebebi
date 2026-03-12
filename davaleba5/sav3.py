number = int(input("Enter a positive number: "))
if number < 0:
    print("Error! ")
else:
    count = 0
    i = 5
    while i <= number:
        print(i)
        count += 1
        i += 5
    print("Total multiples of 5:", count)