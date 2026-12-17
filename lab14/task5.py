import random

numbers = [[random.randint(1, 100) for _ in range(3)] for _ in range(4)]

all_elements = []
for row in numbers:
    all_elements.extend(row)

total = sum(all_elements)
average = total / len(all_elements)
max_val = max(all_elements)
min_val = min(all_elements)

print(numbers)
print(f'Всего элементов: {len(all_elements)}')
print(f'Сумма: {total}')
print(f'Среднее значение: {average:.2f}')
print(f'Максимум: {max_val}')
print(f'Минимум: {min_val}')