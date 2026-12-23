class Monster:
    def __init__(self, title):
        self.title = title

    def introduce(self):
        print(f"Меня зовут {self.title}, и я очень голоден!")


creature = Monster("Упырь")
creature.introduce()