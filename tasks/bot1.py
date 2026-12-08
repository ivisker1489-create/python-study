import asyncio
import requests
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

from config import TOKEN

dp = Dispatcher()

kb = ReplyKeyboardMarkup(
      keyboard=[[KeyboardButton(text="Погода"),
                 KeyboardButton(text="Помощь")]],
      resize_keyboard=True
)

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Привет! Жми кнопку 👇", reply_markup=kb)

def get_weather() -> str:
    r = requests.get("https://api.open-meteo.com/v1/forecast?latitude=53.2&longitude=45.0&current=temperature_2m")
    data = r.json()
    return f"Сейчас в Пензе {data['current']['temperature_2m']}°C"

@dp.message(Command("погода"))
async def weather(message: Message):
    await message.answer(f"Сейчас в Пензе {t}°C")

@dp.message(Command("help"))
async def help_cmd(message: Message):
    await message.answer("Я умею: /start, /help")

@dp.message()
async def reply(message: Message):
    text = message.text.lower()
    if text == "привет":
        await message.answer("Привет! Как дела?")
    elif text == "как дела":
        await message.answer("Отлично, а у тебя?")
    elif text == "погода":
        await message.answer(get_weather())
    elif text == "помощь":
        await message.answer("Я умею: погода, помощь, /погода")
    else:
        await message.answer("Я не понял. Напиши /help")

async def main():
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)

asyncio.run(main())
