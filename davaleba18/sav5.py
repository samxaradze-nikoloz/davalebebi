class person:
    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city
p = person("nika", 16, "tbilisi")
p.age += 1
print(p.name, p.age, p.city)
del p.city
print(p.city)