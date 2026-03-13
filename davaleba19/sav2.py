class employee:
    def __init__(self, name, position, salary):
        self.name = name
        self.position = position
        self.salary = salary
    def showsalary(self, code):
        if code == "1234":
            print(self.salary)
        else:
            print("access denied")
e = employee("nika", "manager", 5000)
e.showsalary("1234")
e.showsalary("0000")