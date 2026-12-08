import asyncio
import requests
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.fsm.storage.memory import MemoryStorage

from config import TOKEN

class Anketa(StatesGroup):
    name = State()
    task = State()
    budget = State()
    contact = State()

dp = Dispatcher(storage=MemoryStorage())

kb = ReplyKeyboardMarkup(
      keyboard=[[KeyboardButton(text="Погода"),
                 KeyboardButton(text="Помощь"),
                 KeyboardButton(text="Анкета")]],
      resize_keyboard=True
)
@dp.message(Command("анкета"))
async def anketa_cmd(message: Message, state: FSMContext):
    await start_anketa(message, state)

async def start_anketa(message: Message, state: FSMContext):
    await message.answer("Как тебя зовут?")
    await state.set_state(Anketa.name)

@dp.message(Anketa.name)
async def get_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("Что нужно сделать?")
    await state.set_state(Anketa.task)

@dp.message(Anketa.task)
async def get_task(message: Message, state: FSMContext):
    await state.update_data(task=message.text)
    await message.answer("Какой бюджет?")
    await state.set_state(Anketa.budget)

@dp.message(Anketa.budget)
async def get_budget(message: Message, state: FSMContext):
    await state.update_data(budget=message.text)
    await message.answer("Как с вами связаться?")
    await state.set_state(Anketa.contact)

@dp.message(Anketa.contact)
async def get_contact(message: Message, state: FSMContext):
    data = await state.get_data()
    await message.answer(
        f"Заявка:\nИмя: {data['name']}\nЗадача: {data['task']}\n"
        f"Бюджет: {data['budget']}\nКонтакт: {message.text}"
    )
    with open("заявки.txt", "a", encoding="utf-8") as f:
        f.write(f"{data['name']} | {data['task']} | {data['budget']} | {message.text}\n")
    await state.clear()

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer('Здравствуйте! Нажмите "Анкета", чтобы оставить заявку', reply_markup=kb)

def get_weather() -> str:
    r = requests.get("https://api.open-meteo.com/v1/forecast?latitude=53.2&longitude=45.0&current=temperature_2m")
    data = r.json()
    return f"Сейчас в Пензе {data['current']['temperature_2m']}°C"

@dp.message(Command("погода"))
async def weather(message: Message):
    await message.answer(get_weather())

@dp.message(Command("help"))
async def help_cmd(message: Message):
    await message.answer("Я умею: /start, /help")

@dp.message()
async def reply(message: Message, state: FSMContext):
    text = message.text.lower()
    if text == "привет":
        await message.answer("Привет! Как дела?")
    elif text == "как дела":
        await message.answer("Отлично, а у тебя?")
    elif text == "погода":
        await message.answer(get_weather())
    elif text == "помощь":
        await message.answer("Я умею: погода, помощь, анкета, /погода")
    elif text == "анкета":
        await start_anketa(message, state)
    else:
        await message.answer("Я не понял. Напиши /help")

async def main():
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)

asyncio.run(main())
