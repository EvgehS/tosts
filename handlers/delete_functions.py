import json
from Config.config import users, User
import logging
import os


# Инициализируем логгер
logger = logging.getLogger(__name__)


# Добавляем пусть до файла с пользователями
current_dir = os.path.dirname(os.path.abspath(__file__))
users_json_file_path = os.path.join(current_dir, '../data/users.json')


# Функция сохранения последнего отправленного пользователю тоста


def change_last_tost(type: str | None, index: int | None, user_id: str):
    users[user_id]['last_tost'] = [type, index]


def save_users():
    with open(users_json_file_path, 'w') as file:
        json.dump(users, file)
    logger.info(users)


def delete_last_tost(user_id: str):
    type = users[user_id]['last_tost'][0]
    ind = users[user_id]['last_tost'][1]
    users[user_id][type].remove(ind)


def select_default_settings(user_id: str):
    users[user_id] = User.default_values
