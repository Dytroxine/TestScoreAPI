import asyncio
from aiogram import Bot, Dispatcher
from handlers import start, register, scores
import os
from dotenv import load_dotenv

load_dotenv()  # загружает .env

BOT_TOKEN = os.getenv("BOT_TOKEN")


async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    dp.include_router(start.router)
    dp.include_router(register.router)
    dp.include_router(scores.router)

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
