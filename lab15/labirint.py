import random

cells = "01лмз"
grid_chars = [random.choice(cells) for _ in range(25)]
grid_chars[0] = "н"
grid_chars[24] = "ф"
board = "".join(grid_chars)

for idx in range(0, 25, 5):
    print(board[idx:idx + 5])

start_r, start_c = 0, 0
for r in range(5):
    for c in range(5):
        if board[r * 5 + c] == "н":
            start_r, start_c = r, c
            print(f"Старт находится в точке: строка {start_r}, столбец {start_c}")

end_r, end_c = 0, 0
for r in range(5):
    for c in range(5):
        if board[r * 5 + c] == "ф":
            end_r, end_c = r, c
            print(f"Финиш находится в точке: строка {end_r}, столбец {end_c}")

steps = abs(start_r - end_r) + abs(start_c - end_c)
print(f"Кратчайший путь по сетке: {steps} шагов")

coins = 0
for r in range(5):
    for c in range(5):
        if board[r * 5 + c] == "м":
            coins += 1
print(f"Собрано монет на карте: {coins} 🟡")

max_hp = 100
trap_count = board.count("л")
monster_count = board.count("з")
dmg = trap_count * 10 + monster_count * 50
hp_left = max(0, max_hp - dmg)

full_hearts = hp_left // 10
empty_hearts = (max_hp - hp_left) // 10
print(f"Ловушки: {trap_count}, монстры: {monster_count}, урон: {dmg} HP, здоровье: {hp_left} HP")
print("♥" * full_hearts + "♡" * empty_hearts)

pretty_map = board
pretty_map = pretty_map.replace("0", "⬜")
pretty_map = pretty_map.replace("1", "⬛")
pretty_map = pretty_map.replace("л", "🔷")
pretty_map = pretty_map.replace("м", "🟡")
pretty_map = pretty_map.replace("ф", "🟫")
pretty_map = pretty_map.replace("з", "🐷")
pretty_map = pretty_map.replace("н", "⭐")

for idx in range(0, 25, 5):
    print(pretty_map[idx:idx + 5])