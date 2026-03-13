class device:
    def __init__(self, brand):
        self.brand = brand
class phone(device):
    def __init__(self, brand, model):
        super().__init__(brand)
        self.model = model
p = phone("apple", "iphone 14")
print(p.brand, p.model)