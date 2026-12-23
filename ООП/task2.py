class Monster:
    def __init__(self, title="Безымянное существо", health=100, attack=10):
        self.title = title
        self.health = int(health)
        self.attack = int(attack)
        print(f"Существо: {self.title} | HP: {self.health} | Атака: {self.attack}")


name_1, hp_1, atk_1 = input("Данные 1-го монстра (имя здоровье урон): ").split()
beast_1 = Monster(name_1, int(hp_1), int(atk_1))

name_2, hp_2, atk_2 = input("Данные 2-го монстра (имя здоровье урон): ").split()
beast_2 = Monster(name_2, int(hp_2), int(atk_2))