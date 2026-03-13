class car:
    company = "toyota"
    def __init__(self, model):
        self.model = model
c1 = car("corolla")
c2 = car("camry")
c3 = car("supra")
print(c1.model, car.company)
print(c2.model, car.company)
print(c3.model, car.company)