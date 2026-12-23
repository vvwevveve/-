catalog = "Роза красный крупный 50, Тюльпан жёлтый маленький 30, Пион розовый средний 60"
items = catalog.split(", ")
print("Доступные растения:")
for item in items:
    print(item)

recipes = "Роза+Тюльпан=Розтюль; Пион+Ромашка=Пиомашка"
first_flower, second_flower = input("Введите два растения через пробел (с заглавной буквы): ").split()
is_found = False

for entry in recipes.split("; "):
    pair, child = entry.split("=")
    p1, p2 = pair.split("+")
    if (first_flower == p1 and second_flower == p2) or (first_flower == p2 and second_flower == p1):
        print(f"Выведен новый сорт: {child}")
        is_found = True

if not is_found:
    print("Скрещивание этих растений невозможно")

name_a = input("Введите название 1-го родительского растения: ")
color_a, size_a, height_a = input("Введите цвет, размер и рост 1-го растения через пробел: ").split()

name_b = input("Введите название 2-го родительского растения: ")
color_b, size_b, height_b = input("Введите цвет, размер и рост 2-го растения через пробел: ").split()

if name_a <= name_b:
    print(f"Цвет гибрида: {color_a}")
else:
    print(f"Цвет гибрида: {color_b}")

if size_a == size_b:
    print(f"Размер гибрида: {size_a}")
elif size_a < size_b:
    print(f"Размер гибрида: {size_a}/{size_b}")
else:
    print(f"Размер гибрида: {size_b}/{size_a}")

h_a = int(height_a)
h_b = int(height_b)
if h_a < h_b:
    print(f"Рост гибрида: {h_a}")
else:
    print(f"Рост гибрида: {h_b}")