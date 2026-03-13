class product:
 def __init__(self,name,price,amount):
  self.name=name
  self.price=price
  self.amount=amount
 def sell(self,qty):
  if qty<=self.amount:
   self.amount-=qty
   print(self.amount)
  else:
   print("notenough")

p=product("apple",2,10)
p.sell(3)
p.sell(5)
p.sell(5)
