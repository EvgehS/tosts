from aiogram.types import KeyboardButton, ReplyKeyboardMarkup, \
    InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder
from Lexicon.lexicon import Lexicon
from Config.config import User, users, tosts


tost_kb_builder = ReplyKeyboardBuilder()
buttons: list[KeyboardButton] = [KeyboardButton(text=Lexicon[tost])
                                 for tost in tosts]
tost_kb_builder.row(*buttons, width=2)
tost_kb: ReplyKeyboardMarkup = tost_kb_builder.as_markup(resize_keyboard=True)


def create_inline_kb(*buttons: str) -> InlineKeyboardMarkup:
    kb_builder = InlineKeyboardBuilder()
    kb_builder.row(*[InlineKeyboardButton(
        text=Lexicon[button]
        if button in Lexicon else button,
        callback_data=button) for button in buttons])
    return kb_builder.as_markup()


# def create_kb_exception(user_id):
#     buttons = []
#     for type in User.default_values:
#         if User.default_values[type] != users[user_id][type]:
#             buttons.append
