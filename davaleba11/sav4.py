numbers = [7, 2, 9, 4, 1, 6]

min = numbers.index(min(numbers))
max = numbers.index(max(numbers))

numbers[min], numbers[max] = numbers[max], numbers[min]

print(numbers)