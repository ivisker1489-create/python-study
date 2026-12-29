# Примеры к теме «JSON» — запусти и сверь вывод с комментариями
# =========================================================
import json
import os

# --- 1. Сохранить словарь в json и загрузить ---
hero = {"имя": "Алекс", "уровень": 5, "hp": 100}
with open("ex12_hero.json", "w", encoding="utf-8") as f:
    json.dump(hero, f, ensure_ascii=False)

with open("ex12_hero.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)

print(loaded)                      # → {'имя': 'Алекс', 'уровень': 5, 'hp': 100}
print(type(loaded))                # → <class 'dict'>  ← это снова СЛОВАРЬ!

# --- 2. Как выглядит файл json на диске ---
with open("ex12_hero.json", "r", encoding="utf-8") as f:
    print(f.read())                # → {"имя": "Алекс", "уровень": 5, "hp": 100}

# --- 3. ensure_ascii: без него и с ним ---
with open("ex12_bad.json", "w", encoding="utf-8") as f:
    json.dump(hero, f)                     # БЕЗ ensure_ascii=False
with open("ex12_bad.json", "r", encoding="utf-8") as f:
    print(f.read())                # → {"\u0438\u043c\u044f": ...} — коды

with open("ex12_good.json", "w", encoding="utf-8") as f:
    json.dump(hero, f, ensure_ascii=False) # С ensure_ascii=False
with open("ex12_good.json", "r", encoding="utf-8") as f:
    print(f.read())                # → {"имя": "Алекс", ...} — нормально

# --- 4. Список словарей → json → загрузить → цикл ---
inventory = [
    {"предмет": "меч", "цена": 1200, "кол-во": 1},
    {"предмет": "зелье", "цена": 50, "кол-во": 10},
    {"предмет": "щит", "цена": 800, "кол-во": 2},
]
with open("ex12_inv.json", "w", encoding="utf-8") as f:
    json.dump(inventory, f, ensure_ascii=False)

with open("ex12_inv.json", "r", encoding="utf-8") as f:
    inv = json.load(f)

for item in inv:
    print(f"{item['предмет']} — {item['цена']} руб. ({item['кол-во']} шт.)")
# → меч — 1200 руб. (1 шт.)
# → зелье — 50 руб. (10 шт.)
# → щит — 800 руб. (2 шт.)

# --- 5. Изменить загруженный сейв и сохранить заново ---
save = {"имя": "Алекс", "уровень": 1, "инвентарь": ["меч"]}
with open("ex12_save.json", "w", encoding="utf-8") as f:
    json.dump(save, f, ensure_ascii=False)

with open("ex12_save.json", "r", encoding="utf-8") as f:
    save = json.load(f)
save["инвентарь"].append("щит")
save["уровень"] += 1
with open("ex12_save.json", "w", encoding="utf-8") as f:
    json.dump(save, f, ensure_ascii=False)

with open("ex12_save.json", "r", encoding="utf-8") as f:
    print(json.load(f))            # → {'имя': 'Алекс', 'уровень': 2, 'инвентарь': ['меч', 'щит']}

# --- Убираем за собой ---
for name in ["ex12_hero.json", "ex12_bad.json", "ex12_good.json", "ex12_inv.json", "ex12_save.json"]:
    if os.path.exists(name):
        os.remove(name)
