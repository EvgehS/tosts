from dataclasses import dataclass
import os
import dotenv
import json
import logging
# Добавляем нужные dataclass


@dataclass
class TgBot:
    token: str


@dataclass
class Config:
    tg_bot: TgBot


# Инициализируем логгер
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.DEBUG,
                    format='[{asctime}] #{levelname:8} {filename}:'
                    '{lineno} - {name} - {message}',
                    style='{')


# Добавляем пути до файлов с тостами и пользователями
current_dir = os.path.dirname(os.path.abspath(__file__))
json_file_path = os.path.join(current_dir, '../data/tosts.json')
users_json_file_path = os.path.join(current_dir, '../data/users.json')


# Инициализируем список тостов и словарь пользователей
tosts = json.load(open(json_file_path))
users = json.load(open(users_json_file_path))
# Создаём класс с начальными настройками пользователя


class User:
    default_values: dict[str, list] = {}


# Добавляем данные в класс
for tost in tosts:
    User.default_values[tost] = [index for index in range(len(tosts[tost]))]
User.default_values['last_tost'] = [None, None]  # [type, ind]


# Добавляем токен бота из окружения
dotenv.load_dotenv()
config = Config(tg_bot=TgBot(token=str(os.getenv('BOT_TOKEN'))))
