original = (1, 2, 3, 4, 5)
newtuple = ()
for x in original:
    newtuple += (x * 2,)
newtuple += (12,)
print(newtuple)