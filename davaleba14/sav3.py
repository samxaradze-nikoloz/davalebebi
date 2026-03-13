list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
common = []
total = 0
for x in list1:
    if x in list2:
        common.append(x)
        total += x
print("common elements:", common)
print("sum:", total)