total = 0
while True:
    price = float(input("Enter product price (0 to stop): "))

    if price == 0:
        break
    elif price < 0:
        print("Error! ")
    else:
        total += price
print("Total:", total)
if total > 100:
    discount_total = total * 0.9
    print("You received 10% discount")
    print("New total:", discount_total)