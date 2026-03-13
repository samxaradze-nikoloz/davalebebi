class laptop:
    def __init__(self, owner, os):
        self.owner = owner
        self._os = os
class gaminglaptop(laptop):
    def __init__(self, owner, os, gpu):
        super().__init__(owner, os)
        self.gpu = gpu

    def show(self):
        print(self.owner, self._os, self.gpu)
g = gaminglaptop("nika", "windows", "rtx 4090")
g.show()