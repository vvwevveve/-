import random

numbers = [[random.randint(1, 100) for _ in range(3)] for _ in range(4)]

print(numbers)

n = 1
for i in numbers:
    print(f'Сумма элементов в строке {n} равна {sum(i)}')
    n += 1

k = 0
for j in numbers:
    k += sum(j)
print(f'Общая сумма всех элементов списка равна {k}')