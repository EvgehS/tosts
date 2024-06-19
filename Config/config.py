from dataclasses import dataclass
import os
import dotenv


@dataclass
class TgBot:
    token: str


@dataclass
class Config:
    tg_bot: TgBot


dotenv.load_dotenv()
config = Config(tg_bot=TgBot(token=os.getenv('BOT_TOKEN')))
