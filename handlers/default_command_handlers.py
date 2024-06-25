from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from aiogram import Router, F
import copy
from Lexicon.lexicon import Lexicon
from Config.config import tosts, default_user_values, users
from functions.functions import (get_tost_type,
                                 save_users,
                                 select_default_settings,
                                 delete_tost)
import random
import logging
from keyboards.keyboards import (tost_kb,
                                 create_inline_kb,
                                 create_inline_kb_exception,
                                 get_exception_buttons)
# Инициализируем логгер
logger = logging.getLogger(__name__)

# Инициализируем роутер
router = Router()

# Хендлеры для отправки /start, /help


@router.message(Command(commands='start'))
async def process_start_command(message: Message):
    await message.answer(text=Lexicon['/start'], reply_markup=tost_kb)
    user_id = str(message.from_user.id)
    if user_id not in users:
        users[user_id] = copy.deepcopy(default_user_values)
        save_users()


@router.message(Command(commands='help'))
async def help_command(message: Message):
    await message.answer(Lexicon['/help'])


# Хендлер для отправки тостов


@router.message(F.text.in_([Lexicon[type] for type in tosts]))
async def send_tost(message: Message):
    user_id = str(message.from_user.id)
    type = get_tost_type(message.text)
    try:
        tost_id = random.choice(users[user_id][type])
        await message.answer(
            tosts[type][tost_id],
            reply_markup=create_inline_kb(Lexicon['tost_inline']))
    except IndexError:
        await message.answer(Lexicon['impossible to choose'])


# Хендлер для исключения тостов


@router.callback_query(F.data == Lexicon['tost_inline'])
async def process_del_command(callback: CallbackQuery):
    tost = callback.message.text
    user_id = str(callback.from_user.id)
    try:
        delete_tost(user_id, tost)
        await callback.answer(Lexicon['successful remove'])
    except Exception as e:
        logger.error(f'Произошла ошибка {e}')
        await callback.answer(Lexicon['unsuccessful remove'])


# Хендлеры для очистки исключений


@router.message(F.text == Lexicon['change_exceptions'])
async def send_exception_list(message: Message):
    if get_exception_buttons(str(message.from_user.id)):
        await message.answer(
            Lexicon['exceptions'],
            reply_markup=create_inline_kb_exception(
                get_exception_buttons(str(message.from_user.id))))
    else:
        await message.answer(Lexicon['no_exceptions'])


@router.callback_query(F.data.in_(['⭕️ ' + Lexicon[type] for type in tosts]
                                  + ['⭕️ ВСЕ КАТЕГОРИИ']))
async def clear_exceptions(callback: CallbackQuery):
    select_default_settings(str(callback.from_user.id), callback.data)
    await callback.message.edit_text(text=Lexicon['successful_clear'])


@router.message(Command(commands='default'))
async def process_default_command(message: Message):
    user_id = str(message.from_user.id)
    select_default_settings(user_id)
    save_users()


@router.message()
async def unknown_command(message: Message):
    logger.debug(f'Было отправлено сообщение {message.text}')
    await message.answer('Неизвестная команда')
