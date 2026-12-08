# Задание 14 — «Парсер: достаём данные из HTML» (М1)
# =========================================================

# API отдаёт данные в JSON. А обычные сайты отдают HTML — страницу
# с разметкой. Парсинг — это вытащить нужное из этой разметки.
#
# Схема парсера — ТРИ шага:
#   import requests
#   from bs4 import BeautifulSoup
#
#   r = requests.get("адрес")              # 1. скачали страницу
#   print(r.status_code)                   #    проверили: 200 = ок
#   soup = BeautifulSoup(r.text, "html.parser")  # 2. распаковали HTML
#   items = soup.find_all("span", class_="text") # 3. нашли нужные куски
#
# r.text — это ВЕСЬ HTML страницы (не json!). BeautifulSoup
# превращает его в «дерево», по которому можно искать.
#
# Поиск кусков:
#   soup.find_all("тег")               → ВСЕ куски с таким тегом
#   soup.find("тег")                   → только ПЕРВЫЙ
#   get_text()                         → вытащить чистый текст из куска
#
# ТРИ ПРАВИЛА, КОТОРЫЕ ЛОМАЮТ БОЛЬШЕ ВСЕГО:
# 1) Классы ищутся с class_ (с подчёркиванием!): find_all("span", class_="text")
# 2) find_all возвращает СПИСОК кусков — к каждому доступ по индексу
#    items[0], а текст из него — items[0].get_text()
# 3) Сайты меняют вёрстку — парсер, работавший вчера, может сломаться
#    завтра. Это нормально: парсеры периодически чинят.

# ===================== ЧАСТЬ 1. СКАЧАЛИ СТРАНИЦУ =====================
#
# Учебный сайт с цитатами (создан специально для тренировки парсинга):
#   https://quotes.toscrape.com
#
# Шаг 1.1 — скачай страницу через requests.get и выведи status_code.
# Шаг 1.2 — выведи ПЕРВЫЕ 300 символов r.text — увидишь HTML-код
#           глазами (это не json, а разметка страницы!).

# Пиши код здесь:
import requests
r = requests.get("https://quotes.toscrape.com")
print(r.status_code)
print(r.text[:300]) 
# ===================== ЧАСТЬ 2. ДОСТАЛИ ЦИТАТЫ =====================
#
# Каждая цитата на странице лежит в теге <span class="text">.
#
# Шаг 2.1 — создай soup: BeautifulSoup(r.text, "html.parser")
# Шаг 2.2 — найди все куски: soup.find_all("span", class_="text")
#           и выведи, СКОЛЬКО их (len) — на странице 10 цитат.
# Шаг 2.3 — выведи чистый текст ПЕРВЫХ трёх цитат (индекс + get_text()).

# Пиши код здесь:
from bs4 import BeautifulSoup
soup = BeautifulSoup(r.text, "html.parser")
soup.find_all("span", class_="text")
quotes = soup.find_all("span", class_="text")
print(len(quotes))
print(quotes[0].get_text())
print(quotes[1].get_text())
print(quotes[2].get_text())
# ===================== ЧАСТЬ 3. ДОСТАЛИ АВТОРОВ =====================
#
# Автор каждой цитаты лежит в теге <small class="author">.
#
# Шаг 3.1 — найди все куски авторов: find_all("small", class_="author")
# Шаг 3.2 — выведи каждого автора циклом for (get_text()).
# Шаг 3.3 — выведи авторов БЕЗ повторений (подсказка: заведи список,
#           добавляй автора через append, только если его там ещё нет:
#           if author not in список).

# Пиши код здесь:
authors = soup.find_all("small", class_="author")
for a in authors:
    print(a.get_text())
unique_authors = []

for a in authors:
    author = a.get_text()
    if author not in unique_authors:
        unique_authors.append(author)

print("Авторы без повторений:")
for author in unique_authors:
    print(author)

# ============ ЗАДАНИЕ 14 (напиши с нуля) — «Цитатник» ============
#
# Собери пары «цитата — автор» в список словарей:
#   1. Скачай https://quotes.toscrape.com
#   2. Достань все цитаты (span class="text") и всех авторов
#      (small class="author") — это два списка одинаковой длины.
#   3. Циклом for по range(len(цитаты)) собери список словарей:
#      {"цитата": ..., "автор": ...} — вспомни уроки 10 и 12.
#   4. Выведи с номерами: «1. <цитата> — <автор>».
#
# Это уже настоящий мини-парсер — такие заказывают на фрилансе.

# Пиши код здесь:
r = requests.get("https://quotes.toscrape.com")
print("Статус:", r.status_code)
quotes = soup.find_all("span", class_="text")
authors = soup.find_all("small", class_="author")
data = []
for i in range(len(quotes)):
    data.append({
        "цитата": quotes[i].get_text(),
        "автор": authors[i].get_text()
        })
for i in range(len(data)):
    print(f"{i + 1}. {data[i]['цитата']} — {data[i]['автор']}")
# ===================== БОНУС (если останется время) =====================
#
# Посчитай, сколько цитат на странице, и выведи самую длинную цитату
# (по числу букв — как «самое длинное» из урока 11, только по списку).
