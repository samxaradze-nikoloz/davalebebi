class creature:
    def __init__(self, name):
        self.name = name
    def say_name(self):
        print(self.name)
class wolf(creature):
    def howl(self):
        print("awooo")
class bird(creature):
    def fly(self):
        print("flying")
w = wolf("grey wolf")
b = bird("sparrow")
w.say_name()
w.howl()
b.say_name()
b.fly()
