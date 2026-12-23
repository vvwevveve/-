team_a = set(input("Сотрудники 1-й смены: ").split())
team_b = set(input("Сотрудники 2-й смены: ").split())
team_c = set(input("Сотрудники 3-й смены: ").split())

suspects = (team_a & team_b) - team_c

print(*sorted(suspects, reverse=True))