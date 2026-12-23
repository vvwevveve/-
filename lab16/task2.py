base_ids = set(input("Введите существующие ID через пробел: ").split())
incoming_ids = input("Введите проверяемые ID через пробел: ").split()

for user_id in incoming_ids:
    if user_id in base_ids:
        print("OK")
    else:
        print("ADDED")
        base_ids.add(user_id)