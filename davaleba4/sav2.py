temp = float(input("Enter temperature: "))

if temp > 30:
    print("Very hot")
elif 20 <= temp <= 30:
    print("Warm")
elif 10 <= temp < 20:
    print("Cool")
else:
    print("Cold")