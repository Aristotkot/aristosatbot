import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import Command

# 🔑 Твой токен
API_TOKEN = "7439211998:AAGPHW7B6-147MP2V7mFpJjQwjBWJ52Zhu0"

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# Главное меню
main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📦 Цены"), KeyboardButton(text="⭐ Отзывы")],
        [KeyboardButton(text="💬 Поддержка"), KeyboardButton(text="🎁 Акции и покупка товара")],
        [KeyboardButton(text="🎁 Получить халяву")]
    ],
    resize_keyboard=True
)

# Стартовое сообщение
@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer(
        "👋 Привет, это бот-магазин *aristosat*!\n\n"
        "📌 *Выберите раздел ниже:*",
        reply_markup=main_menu,
        parse_mode="Markdown"
    )

# Цены
@dp.message(lambda msg: msg.text == "📦 Цены")
async def prices(message: types.Message):
    await message.answer(
        "💰 *Наши цены:*\n\n"
        "1️⃣ Микс (большой пак): *400₽*\n"
        "2️⃣ Дп: *450₽*\n"
        "3️⃣ МаTь и сuн: *600₽*\n\n"
        "🛒 Чтобы купить, напишите сюда: @aristosat",
        parse_mode="Markdown"
    )

# Отзывы
@dp.message(lambda msg: msg.text == "⭐ Отзывы")
async def reviews(message: types.Message):
    await message.answer(
        "📢 *Отзывы наших клиентов:*\n\n"
        "👉 [Перейти к отзывам](https://t.me/aristosat_reviews)",
        parse_mode="Markdown"
    )

# Поддержка
@dp.message(lambda msg: msg.text == "💬 Поддержка")
async def support(message: types.Message):
    await message.answer(
        "✉ *Для связи с поддержкой пиши сюда:* @aristosat",
        parse_mode="Markdown"
    )

# Акции
@dp.message(lambda msg: msg.text == "🎁 Акции и покупка товара")
async def promo(message: types.Message):
    await message.answer(
        "🎉 *Все акции и подробности про товар можно узнать тут —* @aristosat",
        parse_mode="Markdown"
    )

# Халява
@dp.message(lambda msg: msg.text == "🎁 Получить халяву")
async def freebie(message: types.Message):
    # 👉 СЮДА ВСТАВЬ СВОЮ ССЫЛКУ вместо https://example.com
    link_button = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🔥 Забрать халяву", url="https://mega.nz/folder/X2hVnL6T#Xs2D6KKqp3dacW_UtEahCw")]  
        ]
    )
    await message.answer(
        "🎁 *Хочешь халяву?* Лови подарок тут 👇",
        reply_markup=link_button,
        parse_mode="Markdown"
    )

# Запуск бота
async def main():
    print("✅ Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())