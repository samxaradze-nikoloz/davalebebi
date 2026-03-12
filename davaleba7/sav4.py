a = int(input("enter first number: "))
b = int(input("enter second number: "))
total = 0
i = a
while i <= b:
    if i % 2 == 0:
        total += i
    i += 1
print("sum of even numbers:", total)