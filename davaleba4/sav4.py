age = int(input("Enter your age: "))

if age < 5:
    print("Free")
elif age <= 12:
    print("Ticket price: 5")
elif age <= 17:
    print("Ticket price: 8")
elif age >= 65:
    print("Ticket price: 6")
else:
    print("Ticket price: 12")