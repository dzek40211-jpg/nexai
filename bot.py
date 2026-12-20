
import os
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo

TOKEN = os.getenv("BOT_TOKEN")
APP_URL = "https://dzek40211-jpg.github.io/nexai/"

bot = Bot(token=TOKEN)
dp = Dispatcher()

def app_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text="🔵 Открыть NEXAI",
            web_app=WebAppInfo(url=APP_URL)
        )]
    ])

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "🔵 NEXAI — ТВОЙ ИИ-ПОМОЩНИК\n\n"
        "Привет! Рад видеть тебя в NEXAI! 👋\n\n"
        "Я — твой персональный искусственный интеллект. "
        "Здесь ты сможешь задавать вопросы, учиться и создавать что-то новое.\n\n"
        "✨ Что я умею:\n"
        "💬 Отвечать на вопросы\n"
        "📚 Помогать с учёбой\n"
        "🖼 Анализировать изображения\n"
        "🎨 Создавать изображения\n"
        "🎬 Работать с видео\n"
        "📁 Помогать с файлами\n\n"
        "🚀 Нажми кнопку ниже, чтобы начать!\n\n"
        "NEXAI — интеллект без границ.",
        reply_markup=app_keyboard()
    )

@dp.message(Command("app"))
async def app(message: Message):
    await message.answer(
        "🔵 Открывай NEXAI:",
        reply_markup=app_keyboard()
    )

@dp.message(Command("about"))
async def about(message: Message):
    await message.answer(
        "🔵 NEXAI — твой персональный ИИ-помощник."
    )

@dp.message(Command("help"))
async def help_command(message: Message):
    await message.answer(
        "🔵 Помощь NEXAI\n\n"
        "/start — запустить бота\n"
        "/app — открыть приложение\n"
        "/about — о проекте\n"
        "/help — помощь"
    )

async def main():
    if not TOKEN:
        raise RuntimeError("Не задан BOT_TOKEN")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
