import logging
from aiogram import Bot, Dispatcher, executor
from apscheduler.schedulers.asyncio import AsyncIOScheduler
import openai
import requests

# 🔑 Токены
API_TOKEN = "7620347384:AAHT2-YJCRRmP0OrmCGMHPt9n-00mDkQIEQ"
CHANNEL_ID = "@joincryptap"
OPENAI_KEY = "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"

logging.basicConfig(level=logging.INFO)
bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)
scheduler = AsyncIOScheduler()

openai.api_key = OPENAI_KEY

# Получаем новости из Telegram Blog
def get_telegram_news():
    url = "https://telegram.org/blog"
    r = requests.get(url)
    if r.status_code == 200:
        return "📰 Новость: вышло обновление Telegram! (подробности смотри на telegram.org/blog)"
    return "❌ Не удалось загрузить новости."

# AI-пост
def generate_post(topic):
    response = openai.Completion.create(
        model="text-davinci-003",
        prompt=f"Сделай короткий пост для Telegram канала про {topic}, с эмодзи и в дружеском стиле.",
        max_tokens=100
    )
    return response["choices"][0]["text"].strip()

# Отправка поста
async def send_post():
    topics = ["новые стикеры", "подарки Telegram", "новости Telegram"]
    for topic in topics:
        if topic == "новости Telegram":
            post = get_telegram_news()
        else:
            post = generate_post(topic)
        await bot.send_message(CHANNEL_ID, post)

# Запускаем расписание (3 раза в день)
scheduler.add_job(send_post, "cron", hour="10,15,20")

async def on_startup(dp):
    scheduler.start()

if __name__ == "__main__":
    executor.start_polling(dp, on_startup=on_startup)
