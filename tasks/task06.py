secret = 7
попытки = 0
Угадал = False

while попытки < 5:
    guess = int(input("Твое число (1-10):"))
    попытки += 1
    if guess == secret:
        print("Угадал!")
        Угадал = True
        break
    elif guess < secret:
        print ("Бери больше")
    else:
         print("Бери меньше")

if not Угадал:
  print("Попытки кончились. Число было ", secret)