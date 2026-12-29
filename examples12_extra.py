# =========================================================
# УРОК 12. JSON — примеры «ПРЕДСКАЖИ ВЫВОД»
# Читай каждый пример, СНАЧАЛА предскажи, что выведется,
# потом запускай и сверяй. Ошибся — разбери, почему.
# =========================================================
import json

print("--- 1. Словарь → JSON-строка ---")
hero = {"имя": "Алекс", "уровень": 5}
text = json.dumps(hero, ensure_ascii=False)   # dumps = в СТРОКУ (не в файл)
print(text)
# ПРЕДСКАЖИ: что выведется?
# (ответ: {"имя": "Алекс", "уровень": 5})

print("--- 2. Что за тип? ---")
print(type(hero))    # словарь
print(type(text))    # ???
# ПРЕДСКАЖИ: text — это dict или str?

print("--- 3. JSON-строка → словарь ---")
data = '{"имя": "Макс", "уровень": 8}'
player = json.loads(data)          # loads = из СТРОКИ
print(player["уровень"])
# ПРЕДСКАЖИ: что выведется?

print("--- 4. Кириллица без ensure_ascii ---")
text_bad = json.dumps(hero)        # БЕЗ ensure_ascii=False
print(text_bad)
# ПРЕДСКАЖИ: как выглядят русские буквы?

print("--- 5. Список тоже можно ---")
items = ["меч", "щит", "зелье"]
print(json.dumps(items, ensure_ascii=False))
# ПРЕДСКАЖИ: вывод?

print("--- 6. Список словарей (таблица) ---")
inventory = [
    {"предмет": "меч", "цена": 1200},
    {"предмет": "зелье", "цена": 50},
]
print(json.dumps(inventory, ensure_ascii=False))
# ПРЕДСКАЖИ: вывод?

print("--- 7. Сохранить в файл и загрузить ---")
save = {"имя": "Алекс", "уровень": 1, "инвентарь": ["меч"]}
with open("ex12_save.json", "w", encoding="utf-8") as f:
    json.dump(save, f, ensure_ascii=False)      # dump = в ФАЙЛ

with open("ex12_save.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)                       # load = из ФАЙЛА
print(loaded["инвентарь"])
# ПРЕДСКАЖИ: вывод?

print("--- 8. Загруженное — это НАСТОЯЩИЙ словарь ---")
loaded["уровень"] += 1           # можно менять как обычный dict!
loaded["инвентарь"].append("щит")
print(loaded)
# ПРЕДСКАЖИ: какой будет "уровень" и "инвентарь"?

print("--- 9. Вложенность: словарь внутри словаря ---")
hero2 = {
    "имя": "Алекс",
    "статы": {"сила": 10, "ловкость": 7},   # словарь ВНУТРИ словаря
}
print(json.dumps(hero2, ensure_ascii=False))
# ПРЕДСКАЖИ: вывод?

print("--- 10. Круглый цикл: изменили → сохранили ---")
with open("ex12_save.json", "w", encoding="utf-8") as f:
    json.dump(loaded, f, ensure_ascii=False)  # сохранили ИЗМЕНЁННОЕ
with open("ex12_save.json", "r", encoding="utf-8") as f:
    again = json.load(f)
print(again)
# ПРЕДСКАЖИ: теперь в файле что?

print("--- 11. Числа и булевы тоже едут ---")
data2 = {"число": 42, "дробь": 3.14, "флаг": True, "пусто": None}
print(json.dumps(data2, ensure_ascii=False))
# ПРЕДСКАЖИ: как выглядят True и None?

print("--- 12. Убрать за собой ---")
import os
os.remove("ex12_save.json")
print("файл удалён")
