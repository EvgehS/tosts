from aiogram.filters import Command
from aiogram.types import Message
from aiogram import Router, F
from Lexicon.lexicon import Lexicon
from Config.config import tosts, User, users
from handlers.delete_functions import change_last_tost, delete_last_tost
from handlers.delete_functions import save_users, select_default_settings
import random
import logging
from keyboards.keyboards import tost_kb
# Инициализируем логгер
logger = logging.getLogger(__name__)
logger.info('Загружаем тосты')

# Инициализируем роутер
router = Router()

# Хенделеры для отправки тостов


@router.message(Command(commands='start'))
@router.edited_message(Command(commands=['start']))
async def process_start_command(message: Message):
    await message.answer(text=Lexicon['/start'], reply_markup=tost_kb)
    user_id = str(message.from_user.id)
    if user_id not in users:
        users[user_id] = User.default_values
        save_users()


@router.message(Command(commands='help'))
@router.edited_message(Command(commands=['help']))
async def help_command(message: Message):
    await message.answer(Lexicon['/help'])


@router.message(F.text == Lexicon['funny_tost'])
@router.edited_message(F.text == Lexicon['funny_tost'])
async def process_funny_command(message: Message):
    user_id = str(message.from_user.id)
    try:
        tost_id = random.choice(users[user_id]['funny_tosts'])
        await message.answer(tosts['funny_tosts'][tost_id])
        change_last_tost('funny_tosts', tost_id, user_id)
        save_users()
    except IndexError:
        await message.answer(Lexicon['impossible to choose'])


@router.message(F.text == Lexicon['birthday_tost'])
@router.edited_message(F.text == Lexicon['birthday_tost'])
async def process_birthday_command(message: Message):
    user_id = str(message.from_user.id)
    try:
        tost_id = random.choice(users[user_id]['birthday_tosts'])
        await message.answer(tosts['birthday_tosts'][tost_id])
        change_last_tost('birthday_tosts', tost_id, user_id)
        save_users()
    except IndexError:
        await message.answer(Lexicon['impossible to choose'])


@router.message(F.text == Lexicon['parents_tost'])
@router.edited_message(F.text == Lexicon['parents_tost'])
async def process_parents_command(message: Message):
    user_id = str(message.from_user.id)
    try:
        tost_id = random.choice(users[user_id]['parents_tosts'])
        await message.answer(tosts['parents_tosts'][tost_id])
        change_last_tost('parents_tosts', tost_id, user_id)
        save_users()
    except IndexError:
        await message.answer(Lexicon['impossible to choose'])


@router.message(F.text == Lexicon['lady_tost'])
@router.edited_message(F.text == Lexicon['lady_tost'])
async def process_lady_command(message: Message):
    user_id = str(message.from_user.id)
    try:
        tost_id = random.choice(users[user_id]['lady_tosts'])
        await message.answer(tosts['lady_tosts'][tost_id])
        change_last_tost('lady_tosts', tost_id, user_id)
        save_users()
    except IndexError:
        await message.answer(Lexicon['impossible to choose'])


@router.message(F.text == Lexicon['love_tost'])
@router.edited_message(F.text == Lexicon['love_tost'])
async def process_love_command(message: Message):
    user_id = str(message.from_user.id)
    try:
        tost_id = random.choice(users[user_id]['love_tosts'])
        await message.answer(tosts['love_tosts'][tost_id])
        change_last_tost('love_tosts', tost_id, user_id)
        save_users()
    except IndexError:
        await message.answer(Lexicon['impossible to choose'])


@router.message(F.text == Lexicon['wisdom_tost'])
@router.edited_message(F.text == Lexicon['wisdom_tost'])
async def process_wisdom_command(message: Message):
    user_id = str(message.from_user.id)
    try:
        tost_id = random.choice(users[user_id]['wisdom_tosts'])
        await message.answer(tosts['wisdom_tosts'][tost_id])
        change_last_tost('wisdom_tosts', tost_id, user_id)
        save_users()
    except IndexError:
        await message.answer(Lexicon['impossible to choose'])


@router.message(F.text == Lexicon['friends_tost'])
@router.edited_message(F.text == Lexicon['friends_tost'])
async def process_friends_command(message: Message):
    user_id = str(message.from_user.id)
    try:
        tost_id = random.choice(users[user_id]['friends_tosts'])
        await message.answer(tosts['friends_tosts'][tost_id])
        change_last_tost('friends_tosts', tost_id, user_id)
        save_users()
    except IndexError:
        await message.answer(Lexicon['impossible to choose'])


@router.message(F.text == Lexicon['marriage_tost'])
@router.edited_message(F.text == Lexicon['marriage_tost'])
async def process_marriage_command(message: Message):
    user_id = str(message.from_user.id)
    try:
        tost_id = random.choice(users[user_id]['marriage_tosts'])
        await message.answer(tosts['marriage_tosts'][tost_id])
        change_last_tost('marriage_tosts', tost_id, user_id)
        save_users()
    except IndexError:
        await message.answer(Lexicon['impossible to choose'])


@router.message(Command(commands='del_last_tost'))
@router.edited_message(Command(commands='del_last_tost'))
async def process_del_command(message: Message):
    user_id = str(message.from_user.id)
    try:
        delete_last_tost(user_id)
        await message.answer(Lexicon['successful remove'])
        change_last_tost(None, None, user_id)
        save_users()
    except (IndexError, TypeError, KeyError) as e:
        logger.error(f'Произошла ошибка {e}')
        await message.answer(Lexicon['unsuccessful remove'])


@router.message(Command(commands='default'))
@router.edited_message(Command(commands='default'))
async def process_default_command(message: Message):
    user_id = str(message.from_user.id)
    select_default_settings(user_id)
    save_users()


@router.message()
@router.edited_message()
async def unknown_command(message: Message):
    logger.debug(f'Было отправлено сообщение {message.text}')
    await message.answer('Неизвестная команда')
