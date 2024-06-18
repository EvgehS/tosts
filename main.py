import json
import asyncio
import random
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
from config import config
import logging


logger = logging.getLogger(__name__)


async def main():
    logging.basicConfig(level=logging.DEBUG,
                        format='[{asctime}] #{levelname:8} {filename}:'
                        '{lineno} - {name} - {message}',
                        style='{')

    logger.info('Загружаем тосты')
    tosts = json.load(open('tosts.json'))
    logger.info('Запускаем бота')
    bot = Bot(token=config.tg_bot.token)
    dp = Dispatcher()
    logger.info('Бот запущен')

    @dp.message(Command(commands=['start']))
    @dp.edited_message(Command(commands=['start']))
    async def process_start_command(message: Message):
        await message.answer('Привет! \n Я бот, который '
                             'выдаёт случайные тосты. \n'
                             'Используйте команду /help, чтобы увидеть '
                             'доступные команды')
        await message.answer('Не забудьте убедиться, что выданный Вам тост '
                             'уместен в Вашей конкретной ситуации')

    @dp.message(Command(commands=['help']))
    @dp.edited_message(Command(commands=['help']))
    async def help_command(message: Message):
        await message.answer('Напишите команду и я пришлю: \n'
                             '/funny - весёлый тост \n'
                             '/birthday - тост для дня рождения \n'
                             '/parents - тост для родителей \n'
                             '/lady - тост для женщин/девушек \n'
                             '/love - тост за любовь \n'
                             '/wisdom - мудрый тост \n'
                             '/friends - тосты для друзей \n'
                             '/marriage - свадебный тост')

    @dp.message(Command(commands='funny'))
    @dp.edited_message(Command(commands='funny'))
    async def process_funny_command(message: Message):
        await message.answer(random.choice(tosts['funny_tosts']))

    @dp.message(Command(commands='birthday'))
    @dp.edited_message(Command(commands='birthday'))
    async def process_birthday_command(message: Message):
        await message.answer(random.choice(tosts['birthday_tosts']))

    @dp.message(Command(commands='parents'))
    @dp.edited_message(Command(commands='parents'))
    async def process_parents_command(message: Message):
        await message.answer(random.choice(tosts['parents_tosts']))

    @dp.message(Command(commands='lady'))
    @dp.edited_message(Command(commands='lady'))
    async def process_lady_command(message: Message):
        await message.answer(random.choice(tosts['lady_tosts']))

    @dp.message(Command(commands='love'))
    @dp.edited_message(Command(commands='love'))
    async def process_love_command(message: Message):
        await message.answer(random.choice(tosts['love_tosts']))

    @dp.message(Command(commands='wisdom'))
    @dp.edited_message(Command(commands='wisdom'))
    async def process_wisdom_command(message: Message):
        await message.answer(random.choice(tosts['wisdom_tosts']))

    @dp.message(Command(commands='friends'))
    @dp.edited_message(Command(commands='friends'))
    async def process_friends_command(message: Message):
        await message.answer(random.choice(tosts['friends_tosts']))

    @dp.message(Command(commands='marriage'))
    @dp.edited_message(Command(commands='marriage'))
    async def process_marriage_command(message: Message):
        await message.answer(random.choice(tosts['marriage_tosts']))

    @dp.message()
    @dp.edited_message()
    async def unknown_command(message: Message):
        await message.answer('Неизвестная команда')

    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
