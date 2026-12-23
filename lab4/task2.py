import math

ax = float(input("Введите x1: "))
ay = float(input("Введите y1: "))
bx = float(input("Введите x2: "))
by = float(input("Введите y2: "))

dist = math.sqrt((bx - ax) ** 2 + (by - ay) ** 2)
print(dist)