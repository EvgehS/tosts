import asyncio
from aiogram import Bot, Dispatcher
from Config.config import config
import logging
from handlers import default_command_handlers

# инициализируем логгер
logger = logging.getLogger(__name__)

# Функция запуска бота


async def main():
    logger.info('Запускаем бота')
    bot = Bot(token=config.tg_bot.token)
    dp = Dispatcher()
    logger.info('Бот запущен')
    dp.include_router(default_command_handlers.router)

    await dp.start_polling(bot)

# Запускаем функцию main
if __name__ == '__main__':
    asyncio.run(main())
