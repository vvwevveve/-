first_srv = set(input("Файлы на первом сервере: ").split())
second_srv = set(input("Файлы на втором сервере: ").split())

both = first_srv & second_srv
missing = first_srv - second_srv

print("Есть на обоих серверах:", *sorted(both))
print("Утрачены на втором сервере:", *sorted(missing))