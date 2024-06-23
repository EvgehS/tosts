from aiogram.types import KeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder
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
tost_kb: ReplyKeyboardBuilder = tost_kb_builder.as_markup(resize_keyboard=True)
