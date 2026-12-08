# =========================================================
# УРОК 14. Парсер — примеры «ПРЕДСКАЖИ ВЫВОД»
# Сначала предскажи, что выведется, потом запускай и сверяй.
# =========================================================
import requests
from bs4 import BeautifulSoup

print("--- 1. Страница скачалась? ---")
r = requests.get("https://quotes.toscrape.com")
print(r.status_code)
# ПРЕДСКАЖИ: вывод?

print("--- 2. Что такое r.text? ---")
print(len(r.text))          # длина всей страницы
print(r.text[:80])          # первые 80 символов
# ПРЕДСКАЖИ: это json или HTML-разметка?

print("--- 3. Распаковали в soup ---")
soup = BeautifulSoup(r.text, "html.parser")
quotes = soup.find_all("span", class_="text")
print(len(quotes))
# ПРЕДСКАЖИ: сколько цитат на странице? (их 10)

print("--- 4. Текст из куска ---")
print(quotes[0].get_text())
# ПРЕДСКАЖИ: вывод? (первая цитата Эйнштейна)

print("--- 5. Первые три цитаты ---")
for i in range(3):
    print(f"{i + 1}. {quotes[i].get_text()}")
# ПРЕДСКАЖИ: сколько строк выведется?

print("--- 6. Авторы ---")
authors = soup.find_all("small", class_="author")
print(authors[0].get_text())
# ПРЕДСКАЖИ: вывод? (первый автор)

print("--- 7. Все авторы циклом ---")
for a in authors:
    print(a.get_text())
# ПРЕДСКАЖИ: сколько авторов выведется? Есть ли повторы?

print("--- 8. Пары цитата+автор ---")
for i in range(3):
    print(f"{quotes[i].get_text()} — {authors[i].get_text()}")
# ПРЕДСКАЖИ: структура вывода?

print("--- 9. Убрать повторы авторов ---")
unique = []
for a in authors:
    name = a.get_text()
    if name not in unique:
        unique.append(name)
print(unique)
# ПРЕДСКАЖИ: сколько имён в списке? (уникальных меньше 10)

print("--- 10. Самый длинный текст цитаты ---")
best = ""
for q in quotes:
    text = q.get_text()
    if len(text) > len(best):
        best = text
print(best[:60] + "...")
# ПРЕДСКАЖИ: вывод? (начало самой длинной цитаты)
