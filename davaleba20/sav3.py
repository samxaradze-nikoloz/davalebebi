class bank:
 def __init__(self):
  self.__bal=0
 def dep(self,a):
  self.__bal+=a
 def wit(self,a):
  if a<=self.__bal:
   self.__bal-=a
  else:
   print("nomoney")
 def bal(self):
  return self.__bal

b=bank()
b.dep(100)
b.wit(30)
b.wit(100)
print(b.bal())