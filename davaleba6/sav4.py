pin = 1234
attempts = 5
while attempts > 0:
    entered = int(input("enter pin: "))

    if entered == pin:
        print("access granted!")
        break
    else:
        attempts -= 1
        if attempts > 0:
            print("wrong pin attempts left:", attempts)
        else:
            print("account locked")