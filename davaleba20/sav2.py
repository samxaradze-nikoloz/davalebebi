class user:
 def __init__(self,name):
  self.name=name
 def info(self):
  print("user",self.name)

class admin(user):
 def info(self):
  print("admin",self.name)

u=user("nika")
a=admin("gio")
u.info()
a.info()