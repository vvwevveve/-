import math

seat = int(input("Введите номер места (1-36): "))
coupe = math.ceil(seat / 4)
print("Номер купе:", coupe)