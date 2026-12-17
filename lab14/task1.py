import random

numbers = [[random.randint(1, 100) for _ in range(3)] for _ in range(4)]

max_val = numbers[0][0]
max_r = 0
max_c = 0

for r in range(len(numbers)):
    for c in range(len(numbers[r])):
        if numbers[r][c] > max_val:
            max_val = numbers[r][c]
            max_r = r
            max_c = c

print(max_val)
print(max_r + 1, max_c + 1)