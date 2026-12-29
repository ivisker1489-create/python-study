# Примеры к теме «Функции» — запусти и сверь вывод с комментариями
# =========================================================

# --- 1. Простая функция без return ---
def greet(name):
    print(f"Привет, {name}!")

greet("Алекс")        # → Привет, Алекс!
greet("Макс")        # → Привет, Макс!

# --- 2. Функция с return ---
def add(a, b):
    return a + b

print(add(3, 4))     # → 7
result = add(10, 20) # результат можно положить в переменную
print(result)        # → 30
print(add(5, 5) * 2) # → 20

# --- 3. print ПОКАЗЫВАЕТ, return ВОЗВРАЩАЕТ (важная разница!) ---
def wrong(x):
    print(x * 2)     # только показывает, ничего не возвращает

def right(x):
    return x * 2     # возвращает, но ничего не показывает

wrong(5)             # → 10 (на экране)
value = right(5)     # на экране НИЧЕГО, но value = 10
print(value)         # → 10
# wrong(5) + 1       # ← ОШИБКА! None + 1 нельзя
print(right(5) + 1)  # → 11 (вот для чего нужен return)

# --- 4. Функция с if внутри ---
def is_adult(age):
    if age >= 18:
        return True
    else:
        return False

print(is_adult(17))  # → False
print(is_adult(25))  # → True

if is_adult(30):
    print("Можно играть в Зона 7")   # → Можно играть в Зона 7

# --- 5. Функция с for внутри ---
def total(prices):
    s = 0
    for p in prices:
        s += p
    return s

print(total([100, 250, 640]))   # → 990

# --- 6. Функция считает длинные слова ---
def count_long(words, n):
    count = 0
    for w in words:
        if len(w) > n:
            count += 1
    return count

games = ["скайрим", "дота", "киберпанк"]
print(count_long(games, 5))     # → 2 (скайрим и киберпанк длиннее 5)

# --- 7. Функция, вызывающая другую функцию ---
def double(x):
    return x * 2

def quad(x):
    return double(double(x))    # 2 * (2 * x)

print(quad(3))                  # → 12
