class Monster:
    def __init__(self, title, strength, health):
        self.title = title
        self.strength = strength
        self.health = health

    def show_info(self):
        print("=== Карточка монстра ===")
        print(f"Имя: {self.title}")
        print(f"⚔️ Сила: {self.strength}")
        print(f"❤️ Здоровье: {self.health}")
        print("========================")

    def mutate(self):
        self.strength += 5
        print(f"{self.title} прошёл мутацию! Новая сила: ⚔️ {self.strength}")

    def rest(self):
        self.health += 10
        print(f"{self.title} восстановил силы после отдыха! Новое здоровье: ❤️ {self.health}")


beast = Monster("Люкан", 15, 90)
beast.show_info()
beast.mutate()
beast.rest()