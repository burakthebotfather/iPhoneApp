import os
import json
import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.enums import ParseMode
from aiogram.filters import Command
import gspread
from oauth2client.service_account import ServiceAccountCredentials

# Логирование
logging.basicConfig(level=logging.INFO)

# Токен бота из переменной окружения
BOT_TOKEN = os.environ.get("BOT_TOKEN")
if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN is not set in environment variables")

# Google Sheets настройки
scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
creds_json = os.environ.get("GOOGLE_CREDS_JSON")
if not creds_json:
    raise ValueError("GOOGLE_CREDS_JSON is not set in environment variables")

creds_dict = json.loads(creds_json)
creds = ServiceAccountCredentials.from_json_keyfile_dict(creds_dict, scope)
client = gspread.authorize(creds)

# Укажи ID таблицы
TABLE_ID = os.environ.get("TABLE_ID")
if not TABLE_ID:
    raise ValueError("TABLE_ID is not set in environment variables")

sheet = client.open_by_key(TABLE_ID).sheet1

dp = Dispatcher()

@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer("✅ Бот запущен! Отправь сообщение с адресом для теста.")

@dp.message()
async def save_data(message: types.Message):
    # Простая логика: сохраняем текст в таблицу
    sheet.append_row([message.from_user.full_name, message.text])
    await message.answer("✅ Данные записаны в Google Sheets!")

async def main():
    bot = Bot(BOT_TOKEN, parse_mode=ParseMode.HTML)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
