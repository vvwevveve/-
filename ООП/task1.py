class Monster:
    def __init__(self, title="Безымянное существо", health=100, attack=10):
        self.title = title
        self.health = health
        self.attack = attack
        print(f"Создан монстр {self.title} | Здоровье: {self.health} | Урон: {self.attack}")


first_beast = Monster("Дракула", 120, 35)
second_beast = Monster("Люкан", 100, 40)