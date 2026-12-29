# Примеры к теме «Файлы» — запусти и сверь вывод с комментариями
# =========================================================
import os

# --- 1. Записать файл с нуля ("w") и прочитать целиком ---
with open("ex1.txt", "w", encoding="utf-8") as f:
    f.write("Аркания\n")
    f.write("Зона 7\n")
    f.write("Неон-Сити\n")

with open("ex1.txt", "r", encoding="utf-8") as f:
    text = f.read()

print(text)
# → Аркания
# → Зона 7
# → Неон-Сити
# → (пустая строка в конце — от последнего \n)

# --- 2. readlines() — список строк с \n ---
with open("ex1.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

print(lines)
# → ['Аркания\n', 'Зона 7\n', 'Неон-Сити\n']

# --- 3. Перебор по строкам + strip() ---
with open("ex1.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(f"Люблю {line.strip()}!")
# → Люблю Аркания!
# → Люблю Зона 7!
# → Люблю Неон-Сити!

# --- 4. Дописать в конец ("a") — старое не стирается ---
with open("ex1.txt", "a", encoding="utf-8") as f:
    f.write("Битва\n")

with open("ex1.txt", "r", encoding="utf-8") as f:
    print(f.read())
# → Аркания
# → Зона 7
# → Неон-Сити
# → Битва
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
print(f"Самое длинное: {best}")                 # → Самое длинное: Неон-Сити

# --- 6. Счётчик номеров строк ---
i = 1
with open("ex1.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(f"{i}. {line.strip()}")
        i += 1
# → 1. Аркания
# → 2. Зона 7
# → 3. Неон-Сити
# → 4. Битва

# --- Убираем за собой ---
os.remove("ex1.txt")
