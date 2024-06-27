import json
from Config.config import users, default_user_values, tosts
import logging
import os
from Lexicon.lexicon import Lexicon
import copy

# Инициализируем логгер
logger = logging.getLogger(__name__)


# Добавляем пусть до файла с пользователями
current_dir = os.path.dirname(os.path.abspath(__file__))
users_json_file_path = os.path.join(current_dir, '../data/users.json')


# Функция сохранения данных пользователей


def save_users() -> None:
    with open(users_json_file_path, 'w') as file:
        json.dump(users, file)

# Функция удаления тоста (по его тексту)


def delete_tost(user_id: str, tost: str) -> None:
    type, ind = _get_tost_ind(tost)
    users[user_id][type].remove(ind)
    save_users()


# Функция сброса исключений
def select_default_settings(user_id: str, text: str) -> None:
    text = text[3:]
    if text == 'ВСЕ КАТЕГОРИИ':
        users[user_id] = copy.deepcopy(default_user_values)
    else:
        type = get_tost_type(text)
        users[user_id][type] = default_user_values[type].copy()
    save_users()

# Функция получения id и type тоста по его тексту


def _get_tost_ind(tost: str) -> tuple[str, int]:
    for type in tosts:
        try:
            return [type, tosts[type].index(tost)]
        except Exception:
            continue

# Функция получения типа тоста по его кнопке


def get_tost_type(type_text: str) -> str:
    for type in tosts:
        if Lexicon[type] == type_text:
            return type
