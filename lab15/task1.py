labyrinth = input('Введите строку лабиринта: ')
hp = 100

for n in range(0, 25, 5):
    print(labyrinth[n:n+5])

entrance_i = labyrinth.index('н')
exit_i = labyrinth.index('ф')

entrance_r = entrance_i // 5
entrance_c = entrance_i % 5
exit_r = exit_i // 5
exit_c = exit_i % 5

print(f'Вход в лабиринт находится: строчка {entrance_r+1}, столбец {entrance_c+1}')
print(f'Выход из лабиринта находится: строчка {exit_r+1}, столбец {exit_c+1}')

coin_count = labyrinth.count('м')
enemy = labyrinth.count('з')
trap = labyrinth.count('л')

hp = hp - (enemy * 50) - (trap * 10)
print(f'Собрано монет: {coin_count}')
print('Оставшееся здоровье: ', end='')
for _ in range(10):
    if hp > 0:
        print('♥', end='')
        hp -= 10
    else:
        print('♡', end='')
print()