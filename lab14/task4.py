import random

numbers = [[random.randint(1, 100) for _ in range(3)] for _ in range(4)]

min_val = numbers[0][0]
min_r = 0
min_c = 0

for r in range(len(numbers)):
    for c in range(len(numbers[r])):
        if numbers[r][c] < min_val:
            min_val = numbers[r][c]
            min_r = r
            min_c = c

print(numbers)
print(min_val)
print(min_r + 1, min_c + 1)