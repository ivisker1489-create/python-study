# =========================================================
# УРОК 13. API — примеры «ПРЕДСКАЖИ ВЫВОД»
# Сначала предскажи, что выведется, потом запускай и сверяй.
# Для работы нужен интернет.
# =========================================================
import requests

print("--- 1. Что такое status_code? ---")
r = requests.get("https://api.ipify.org?format=json")
print(r.status_code)
# ПРЕДСКАЖИ: что выведется? (подсказка: 200 = всё хорошо)

print("--- 2. Ответ как JSON ---")
print(r.json())
# ПРЕДСКАЖИ: что за тип у r.json()? (словарь? список? строка?)

print("--- 3. Достаём по ключу ---")
data = r.json()
print(data["ip"])
# ПРЕДСКАЖИ: что выведется?

print("--- 4. Факт о котах ---")
r2 = requests.get("https://catfact.ninja/fact")
fact = r2.json()
print(fact["fact"])
# ПРЕДСКАЖИ: вывод? (не угадаешь текст, но угадай ТИП: число или строка?)

print("--- 5. Возраст по имени ---")
r3 = requests.get("https://api.agify.io?name=иван")
info = r3.json()
print(info)
# ПРЕДСКАЖИ: какие ключи будут в словаре? (посмотри на вывод)

print("--- 6. Достаём вложенное ---")
print(info["age"])
# ПРЕДСКАЖИ: вывод? (число)

print("--- 7. Погода в Москве (вложенный словарь) ---")
r4 = requests.get("https://api.open-meteo.com/v1/forecast?latitude=55.75&longitude=37.61&current=temperature_2m")
w = r4.json()
print(w["current"])
# ПРЕДСКАЖИ: что за структура у w["current"]?

print("--- 8. Сама температура ---")
print(f"В Москве сейчас {w['current']['temperature_2m']}°C")
# ПРЕДСКАЖИ: вывод? (число с градусами)

print("--- 9. Курс доллара (глубокая вложенность) ---")
r5 = requests.get("https://open.er-api.com/v6/latest/USD")
cur = r5.json()
print(f"1 доллар = {cur['rates']['RUB']} рублей")
# ПРЕДСКАЖИ: сколько сейчас рублей за доллар? (не знаешь точно —
# но структуру предскажи: ключ внутри ключа)

print("--- 10. Список в ответе ---")
r6 = requests.get("https://jsonplaceholder.typicode.com/todos/1")
todo = r6.json()
print(todo)
# ПРЕДСКАЖИ: словарь или список? Какие ключи внутри?
