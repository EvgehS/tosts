from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from aiogram import Router, F
from Lexicon.lexicon import Lexicon
from Config.config import tosts, User, users
from handlers.delete_functions import delete_tost, \
    save_users, select_default_settings
import random
import logging
from keyboards.keyboards import tost_kb, create_inline_kb
# Инициализируем логгер
logger = logging.getLogger(__name__)
logger.info('Загружаем тосты')

# Инициализируем роутер
router = Router()

# Хенделеры для отправки тостов


@router.message(Command(commands='start'))
async def process_start_command(message: Message):
    await message.answer(text=Lexicon['/start'], reply_markup=tost_kb)
    user_id = str(message.from_user.id)
    if user_id not in users:
        users[user_id] = User.default_values
        save_users()


@router.message(Command(commands='help'))
async def help_command(message: Message):
    await message.answer(Lexicon['/help'])


@router.message(F.text == Lexicon['funny_tost'])
async def process_funny_command(message: Message):
    user_id = str(message.from_user.id)
    try:
        tost_id = random.choice(users[user_id]['funny_tosts'])
        logger.info(tost_id)
        await message.answer(
            tosts['funny_tosts'][tost_id],
            reply_markup=create_inline_kb('Больше не показывать'))
    except IndexError:
        await message.answer(Lexicon['impossible to choose'])


@router.message(F.text == Lexicon['birthday_tost'])
async def process_birthday_command(message: Message):
    user_id = str(message.from_user.id)
    try:
        tost_id = random.choice(users[user_id]['birthday_tosts'])
        await message.answer(tosts['birthday_tosts'][tost_id])
    except IndexError:
        await message.answer(Lexicon['impossible to choose'])


@router.message(F.text == Lexicon['parents_tost'])
async def process_parents_command(message: Message):
    user_id = str(message.from_user.id)
    try:
        tost_id = random.choice(users[user_id]['parents_tosts'])
        await message.answer(tosts['parents_tosts'][tost_id])
    except IndexError:
        await message.answer(Lexicon['impossible to choose'])


@router.message(F.text == Lexicon['lady_tost'])
async def process_lady_command(message: Message):
    user_id = str(message.from_user.id)
    try:
        tost_id = random.choice(users[user_id]['lady_tosts'])
        await message.answer(tosts['lady_tosts'][tost_id])
    except IndexError:
        await message.answer(Lexicon['impossible to choose'])


@router.message(F.text == Lexicon['love_tost'])
async def process_love_command(message: Message):
    user_id = str(message.from_user.id)
    try:
        tost_id = random.choice(users[user_id]['love_tosts'])
        await message.answer(tosts['love_tosts'][tost_id])
    except IndexError:
        await message.answer(Lexicon['impossible to choose'])


@router.message(F.text == Lexicon['wisdom_tost'])
async def process_wisdom_command(message: Message):
    user_id = str(message.from_user.id)
    try:
        tost_id = random.choice(users[user_id]['wisdom_tosts'])
        await message.answer(tosts['wisdom_tosts'][tost_id])
    except IndexError:
        await message.answer(Lexicon['impossible to choose'])


@router.message(F.text == Lexicon['friends_tost'])
async def process_friends_command(message: Message):
    user_id = str(message.from_user.id)
    try:
        tost_id = random.choice(users[user_id]['friends_tosts'])
        await message.answer(tosts['friends_tosts'][tost_id])
    except IndexError:
        await message.answer(Lexicon['impossible to choose'])


@router.message(F.text == Lexicon['marriage_tost'])
async def process_marriage_command(message: Message):
    user_id = str(message.from_user.id)
    try:
        tost_id = random.choice(users[user_id]['marriage_tosts'])
        await message.answer(tosts['marriage_tosts'][tost_id])
    except IndexError:
        await message.answer(Lexicon['impossible to choose'])


@router.message(Command(commands='default'))
async def process_default_command(message: Message):
    user_id = str(message.from_user.id)
    select_default_settings(user_id)
    save_users()


@router.callback_query(F.data == 'Больше не показывать')
async def process_del_command(callback: CallbackQuery):
    tost = callback.message.text
    user_id = str(callback.from_user.id)
    try:
        delete_tost(user_id, tost)
        await callback.answer(Lexicon['successful remove'])
    except Exception as e:
        logger.error(f'Произошла ошибка {e}')
        await callback.answer(Lexicon['unsuccessful remove'])


@router.message()
async def unknown_command(message: Message):
    logger.debug(f'Было отправлено сообщение {message.text}')
    await message.answer('Неизвестная команда')
