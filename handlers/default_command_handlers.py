from aiogram.filters import Command
from aiogram.types import Message
from aiogram import Router
from Lexicon.lexicon import Lexicon
import json
import random
import logging

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.DEBUG,
                    format='[{asctime}] #{levelname:8} {filename}:'
                    '{lineno} - {name} - {message}',
                    style='{')
logger.info('Загружаем тосты')


router = Router()
tosts = json.load(open('data/tosts.json'))


@router.message(Command(commands=['start']))
@router.edited_message(Command(commands=['start']))
async def process_start_command(message: Message):
    logger.info('Запущена команда start')
    await message.answer(Lexicon['/start'])


@router.message(Command(commands=['help']))
@router.edited_message(Command(commands=['help']))
async def help_command(message: Message):
    await message.answer(Lexicon['/help'])


@router.message(Command(commands='funny'))
@router.edited_message(Command(commands='funny'))
async def process_funny_command(message: Message):
    await message.answer(random.choice(tosts['funny_tosts']))


@router.message(Command(commands='birthday'))
@router.edited_message(Command(commands='birthday'))
async def process_birthday_command(message: Message):
    await message.answer(random.choice(tosts['birthday_tosts']))


@router.message(Command(commands='parents'))
@router.edited_message(Command(commands='parents'))
async def process_parents_command(message: Message):
    await message.answer(random.choice(tosts['parents_tosts']))


@router.message(Command(commands='lady'))
@router.edited_message(Command(commands='lady'))
async def process_lady_command(message: Message):
    await message.answer(random.choice(tosts['lady_tosts']))


@router.message(Command(commands='love'))
@router.edited_message(Command(commands='love'))
async def process_love_command(message: Message):
    await message.answer(random.choice(tosts['love_tosts']))


@router.message(Command(commands='wisdom'))
@router.edited_message(Command(commands='wisdom'))
async def process_wisdom_command(message: Message):
    await message.answer(random.choice(tosts['wisdom_tosts']))


@router.message(Command(commands='friends'))
@router.edited_message(Command(commands='friends'))
async def process_friends_command(message: Message):
    await message.answer(random.choice(tosts['friends_tosts']))


@router.message(Command(commands='marriage'))
@router.edited_message(Command(commands='marriage'))
async def process_marriage_command(message: Message):
    await message.answer(random.choice(tosts['marriage_tosts']))


@router.message()
@router.edited_message()
async def unknown_command(message: Message):
    await message.answer('Неизвестная команда')
