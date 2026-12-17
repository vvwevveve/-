import random

n = int(input('Введите количество элементов: '))
numbers = [random.randint(-100, 100) for _ in range(n)]

print(numbers)

positive = []
for x in numbers:
    if x > 0:
        positive.append(x)
print(f'Положительные элементы: {positive}')

negative = []
for x in numbers:
    if x < 0:
        negative.append(x)
print(f'Отрицательные элементы: {negative}')

zero_count = 0
for x in numbers:
    if x == 0:
        zero_count += 1
print(f'Количество нулей: {zero_count}')

if len(numbers) > 0:
    avg = sum(numbers) / len(numbers)
    print(f'Среднее арифметическое: {avg:.2f}')