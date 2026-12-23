class Zombie:
    def __init__(self, title, health):
        self.title = title
        self.health = health

    def bite(self, hit):
        self.health = max(0, self.health - hit)
        print(f"У зомби {self.title} осталось здоровья: {self.health}")


walker = Zombie("Мясник", 100)
bite_power = int(input("Введите урон от укуса: "))
walker.bite(bite_power)