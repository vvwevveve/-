class Monster:
    def __init__(self, title, health, attack):
        self.title = title
        self.health = health
        self.attack = attack

    def show_info(self):
        print("=== Характеристики ===")
        print(f"Монстр: {self.title}")
        print(f"❤️ Здоровье: {self.health}")
        print(f"⚔️ Урон: {self.attack}")
        print("======================")


creature = Monster("Горгуля", 120, 18)
creature.show_info()