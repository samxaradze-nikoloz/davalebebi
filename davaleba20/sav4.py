class shape:
 def area(self):
  return 0

class rect(shape):
 def __init__(self,w,h):
  self.w=w
  self.h=h
 def area(self):
  return self.w*self.h

class circ(shape):
 def __init__(self,r):
  self.r=r
 def area(self):
  return 3.14*self.r*self.r

r=rect(5,4)
c=circ(3)
print(r.area())
print(c.area())
