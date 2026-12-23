all_workers = set()
for num in range(11):
    all_workers.add(str(num))

office_1 = set(input("Табельные номера 1-го отдела: ").split())
office_2 = set(input("Табельные номера 2-го отдела: ").split())
office_3 = set(input("Табельные номера 3-го отдела: ").split())

present = office_1 | office_2 | office_3
absent = all_workers - present

print("Не вышли на работу:", *sorted(absent))