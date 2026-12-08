# Примеры к теме «Файлы» — запусти и сверь вывод с комментариями
# =========================================================
import os

# --- 1. Записать файл с нуля ("w") и прочитать целиком ---
with open("ex1.txt", "w", encoding="utf-8") as f:
    f.write("Скайрим\n")
    f.write("Тарков\n")
    f.write("Киберпанк\n")

with open("ex1.txt", "r", encoding="utf-8") as f:
    text = f.read()

print(text)
# → Скайрим
# → Тарков
# → Киберпанк
# → (пустая строка в конце — от последнего \n)

# --- 2. readlines() — список строк с \n ---
with open("ex1.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

print(lines)
# → ['Скайрим\n', 'Тарков\n', 'Киберпанк\n']

# --- 3. Перебор по строкам + strip() ---
with open("ex1.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(f"Люблю {line.strip()}!")
# → Люблю Скайрим!
# → Люблю Тарков!
# → Люблю Киберпанк!

# --- 4. Дописать в конец ("a") — старое не стирается ---
with open("ex1.txt", "a", encoding="utf-8") as f:
    f.write("Дота\n")

with open("ex1.txt", "r", encoding="utf-8") as f:
    print(f.read())
# → Скайрим
# → Тарков
# → Киберпанк
# → Дота
# → (пустая строка)

# --- 5. Обработка: сколько строк и самая длинная ---
with open("ex1.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

print(f"Строк в файле: {len(lines)}")          # → Строк в файле: 4

best = ""
for line in lines:
    word = line.strip()
    if len(word) > len(best):
        best = word
print(f"Самое длинное: {best}")                 # → Самое длинное: Киберпанк

# --- 6. Счётчик номеров строк ---
i = 1
with open("ex1.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(f"{i}. {line.strip()}")
        i += 1
# → 1. Скайрим
# → 2. Тарков
# → 3. Киберпанк
# → 4. Дота

# --- Убираем за собой ---
os.remove("ex1.txt")
