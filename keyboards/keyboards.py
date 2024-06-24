from aiogram.types import KeyboardButton, ReplyKeyboardMarkup, \
    InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder
from Lexicon.lexicon import Lexicon


tost_kb_builder = ReplyKeyboardBuilder()
buttons: list[KeyboardButton] = [KeyboardButton(text=Lexicon[tost])
                                 for tost in ['funny_tost',
                                              'birthday_tost',
                                              'parents_tost',
                                              'lady_tost',
                                              'love_tost',
                                              'wisdom_tost',
                                              'friends_tost',
                                              'marriage_tost']]
tost_kb_builder.row(*buttons, width=2)
tost_kb: ReplyKeyboardMarkup = tost_kb_builder.as_markup(resize_keyboard=True)


def create_inline_kb(*buttons: str) -> InlineKeyboardMarkup:
    kb_builder = InlineKeyboardBuilder()
    kb_builder.row(*[InlineKeyboardButton(
        text=Lexicon[button]
        if button in Lexicon else button,
        callback_data=button) for button in buttons])
    return kb_builder.as_markup()
