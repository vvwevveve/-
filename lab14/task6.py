import random

numbers = [[random.randint(1, 100) for _ in range(3)] for _ in range(4)]

print('Исходная матрица:')
for row in numbers:
    print(row)

transposed = [[numbers[j][i] for j in range(len(numbers))] for i in range(len(numbers[0]))]

print('Транспонированная матрица:')
for row in transposed:
    print(row)