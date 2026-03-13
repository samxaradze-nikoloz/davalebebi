class item:
 def __init__(self,n,p):
  self.n=n
  self.p=p

class cart:
 def __init__(self):
  self.items=[]
 def add(self,i):
  self.items.append(i)
 def total(self):
  t=0
  for i in self.items:
   t+=i.p
  return t

c=cart()
i1=item("apple",2)
i2=item("bread",3)
i3=item("milk",4)
c.add(i1)
c.add(i2)
c.add(i3)
print(c.total())
