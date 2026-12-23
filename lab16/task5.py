log_1 = set(input("Адреса 1-го узла: ").split())
log_2 = set(input("Адреса 2-го узла: ").split())
log_3 = set(input("Адреса 3-го узла: ").split())

common_all = log_1 & log_2 & log_3
all_seen = log_1 | log_2 | log_3
result = all_seen - common_all

print(result)