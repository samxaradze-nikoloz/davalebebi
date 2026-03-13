class bankaccount:
    def __init__(self, balance):
        self.__balance = balance
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        print(self.__balance)
b = bankaccount(100)
b.deposit(50)
b.deposit(-10)
