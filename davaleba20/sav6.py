class student:
 def __init__(self,name,g):
  self.name=name
  self.g=g

class uni:
 def __init__(self):
  self.studs=[]
 def add(self,s):
  self.studs.append(s)
 def best(self):
  b=self.studs[0]
  for s in self.studs:
   if s.g>b.g:
    b=s
  return b.name

u=uni()
s1=student("nika",3.2)
s2=student("ana",3.9)
s3=student("gio",3.5)
u.add(s1)
u.add(s2)
u.add(s3)
print(u.best())