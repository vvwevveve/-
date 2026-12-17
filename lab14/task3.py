import random

numbers = [[random.randint(-50, 50) for _ in range(3)] for _ in range(4)]

sorted_numbers = []
for i in range(len(numbers)):
    op = []
    for j in range(len(numbers[i])):
        if numbers[i][j] > 0:
            op.append(numbers[i][j])
    sorted_numbers.append(op)

print(f'Исходный список: {numbers}')
for i in range(len(sorted_numbers)):
    print(f'Строка {i+1}: {sorted_numbers[i]}')