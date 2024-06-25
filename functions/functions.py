import json
from Config.config import users, User, tosts
import logging
import os
from Lexicon.lexicon import Lexicon


# Инициализируем логгер
logger = logging.getLogger(__name__)


# Добавляем пусть до файла с пользователями
current_dir = os.path.dirname(os.path.abspath(__file__))
users_json_file_path = os.path.join(current_dir, '../data/users.json')


# Функция сохранения последнего отправленного пользователю тоста


def save_users() -> None:
    with open(users_json_file_path, 'w') as file:
        json.dump(users, file)


def delete_tost(user_id: str, tost: str) -> None:
    type, ind = _get_tost_ind(tost)
    users[user_id][type].remove(ind)
    save_users()


def select_default_settings(user_id: str):
    users[user_id] = User.default_values


def _get_tost_ind(tost: str) -> tuple[str, int]:
    for type in tosts:
        try:
            return [type, tosts[type].index(tost)]
        except Exception:
            continue


def get_tost_type(type_text):
    for type in tosts:
        if Lexicon[type] == type_text:
            return type
