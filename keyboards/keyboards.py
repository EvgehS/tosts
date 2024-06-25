from aiogram.types import KeyboardButton, ReplyKeyboardMarkup, \
    InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder
from Lexicon.lexicon import Lexicon
from Config.config import default_user_values, users, tosts


tost_kb_builder = ReplyKeyboardBuilder()
buttons: list[KeyboardButton] = [KeyboardButton(text=Lexicon[tost])
                                 for tost in tosts]
buttons.append(KeyboardButton(text=Lexicon['change_exceptions']))
tost_kb_builder.row(*buttons, width=2)
tost_kb: ReplyKeyboardMarkup = tost_kb_builder.as_markup(resize_keyboard=True)


def create_inline_kb(*buttons: str) -> InlineKeyboardMarkup:
    kb_builder = InlineKeyboardBuilder()
    kb_builder.row(*[InlineKeyboardButton(
        text=Lexicon[button]
        if button in Lexicon else button,
        callback_data=button) for button in buttons])
    return kb_builder.as_markup()


def create_inline_kb_exception(buttons: list) -> InlineKeyboardMarkup:
    kb_builder = InlineKeyboardBuilder()
    kb_builder.row(*[InlineKeyboardButton(
        text=button, callback_data=button) for button in buttons], width=1)
    return kb_builder.as_markup(resize_keyboard=True)


def get_exception_buttons(user_id: str) -> list:
    buttons = []
    for type in default_user_values:
        if default_user_values[type] != users[user_id][type]:
            buttons.append(f'⭕️ {Lexicon[type]}')
    return buttons + ['⭕️ ВСЕ КАТЕГОРИИ'] * (buttons != [])
