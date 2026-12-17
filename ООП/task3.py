class Monster:
    def __init__(self, name='Неизвестная тварь', hp=100, dmg=10):
        self.name = name
        self.hp = hp
        self.dmg = dmg

print('Введите данные первого монстра: имя, HP и урон через пробел.')
data1 = input().split()
name1 = data1[0]
hp1 = int(data1[1])
dmg1 = int(data1[2])

print('Введите данные второго монстра: имя, HP и урон через пробел.')
data2 = input().split()
name2 = data2[0]
hp2 = int(data2[1])
dmg2 = int(data2[2])

m1 = Monster(name1, hp1, dmg1)
m2 = Monster(name2, hp2, dmg2)

if m1.dmg <= 0 and m2.dmg <= 0:
    print('Ничья')
else:
    while m1.hp > 0 and m2.hp > 0:
        m2.hp -= m1.dmg
        if m2.hp < 0:
            m2.hp = 0
        print(f'{m1.name} наносит удар по {m2.name}\nУ {m2.name} осталось {m2.hp} HP\n')
        if m2.hp == 0:
            print(f'Победил {m1.name}')
            break

        m1.hp -= m2.dmg
        if m1.hp < 0:
            m1.hp = 0
        print(f'{m2.name} наносит удар по {m1.name}\nУ {m1.name} осталось {m1.hp} HP\n')
        if m1.hp == 0:
            print(f'Победил {m2.name}')
            break