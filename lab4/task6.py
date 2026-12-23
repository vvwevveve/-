import math

degrees = float(input("Введите угол в градусах: "))
rad = math.radians(degrees)

answer = math.sin(rad) + math.cos(rad) + math.tan(rad)
print(answer)