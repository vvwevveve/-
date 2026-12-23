class Monster:
    def __init__(self, title="Безымянное существо", health=100, attack=10):
        self.title = title
        self.health = int(health)
        self.attack = int(attack)
        print(f"Боец готов: {self.title} (HP: {self.health}, Урон: {self.attack})")


name_1, hp_1, atk_1 = input("Введите имя, здоровье и урон 1-го бойца через пробел: ").split()
fighter_1 = Monster(name_1, int(hp_1), int(atk_1))

name_2, hp_2, atk_2 = input("Введите имя, здоровье и урон 2-го бойца через пробел: ").split()
fighter_2 = Monster(name_2, int(hp_2), int(atk_2))

while fighter_1.health > 0 and fighter_2.health > 0:
    fighter_2.health = max(0, fighter_2.health - fighter_1.attack)
    print(f"{fighter_1.title} атакует! У {fighter_2.title} осталось {fighter_2.health} HP")
    if fighter_2.health == 0:
        print(f"Победу одержал {fighter_1.title}!")
        break

    fighter_1.health = max(0, fighter_1.health - fighter_2.attack)
    print(f"{fighter_2.title} отвечает ударом! У {fighter_1.title} осталось {fighter_1.health} HP")
    if fighter_1.health == 0:
        print(f"Победу одержал {fighter_2.title}!")
        break