numbers = [2, 4, 5, 6, 4, 8, 10, 5, 2]
even_numbers = []
for n in numbers:
    if n % 2 == 0 and n not in even_numbers:
        even_numbers.append(n)
print(even_numbers)