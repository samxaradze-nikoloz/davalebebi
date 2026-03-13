class animal:
    def sound(self):
        print("animal sound")
class dog(animal):
    def sound(self):
        super().sound()
        print("dog barks")
d = dog()
d.sound()