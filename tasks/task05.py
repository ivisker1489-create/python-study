# task05.py — «Угадай число» с 5 попытками
# secret = 7, у игрока максимум 5 попыток.
# Угадал — выходим рано (break). Попытки кончились — «проигрыш».

secret = 7
попытки = 0
угадал = False

while попытки < 5:
    guess = int(input("Твое число (1-10): "))
    попытки += 1
    if guess == secret:
        print("Угадал!")
        угадал = True
        break
    elif guess < secret:
        print("Бери больше")
    else:
        print("Бери меньше")

if not угадал:
    print("Попытки кончились. Число было", secret)
