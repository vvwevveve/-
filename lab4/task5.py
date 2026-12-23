total_min = int(input("Введите количество минут: "))

hours = total_min // 60
rem_min = total_min % 60

print(f"{total_min} мин. — это {hours} ч. {rem_min} мин.")