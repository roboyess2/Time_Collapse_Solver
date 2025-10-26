from aiogram import Bot,Dispatcher
import asyncio

async def main():

    bot = Bot(token = "8111697471:AAFhzRhYJFNmpktmfaYGX8994WRvIv6x7K0")
    dp = Dispatcher()
    dp.include_router(router)
    await dp.start_polling(bot)


