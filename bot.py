import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.types import BotCommand
from config import NAME, ABOUT, DESCRIPTION, get_token
from handlers import router

async def main():
    async with Bot(token=get_token()) as bot:
        for language in ("", "km"):
            await bot.set_my_name(name=NAME, language_code=language)
            await bot.set_my_short_description(short_description=ABOUT, language_code=language)
            await bot.set_my_description(description=DESCRIPTION, language_code=language)
            await bot.set_my_commands([
                BotCommand(command="start", description="ចាប់ផ្តើម"),
                BotCommand(command="help", description="ជំនួយ"),
                BotCommand(command="cancel", description="ត្រឡប់ទៅម៉ឺនុយ"),
            ], language_code=language)
        await bot.delete_webhook(drop_pending_updates=False)
        dp = Dispatcher()
        dp.include_router(router)
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types(), close_bot_session=False)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
