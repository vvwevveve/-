pupils = int(input("Введите количество школьников: "))
fruits = int(input("Введите количество мандаринов: "))

each_gets = fruits // pupils
leftover = fruits % pupils

print("Каждому достанется мандаринов:", each_gets)
print("Останется в корзине:", leftover)