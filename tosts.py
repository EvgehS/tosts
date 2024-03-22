import requests
from random import randrange
from bs4 import BeautifulSoup
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
import asyncio
from time import time
start = time()
tosts: list = []


async def parsing(gt):
    soup = BeautifulSoup(gt.text.replace('<br />', '\n'), 'html.parser')
    links = soup.find_all('p')
    for link in links:
        tosts.append(link.get_text())


async def fitting():
    i = 1
    page = requests.get('https://pozdravok.com/toast/korotkie/')
    tasks = [parsing(page)]
    while True:
        i += 1
        page = requests.get(f'https://pozdravok.com/toast/korotkie/{i}.htm')
        if page.status_code == 404:
            break
        tasks.append(parsing(page))
    await asyncio.gather(*tasks)
asyncio.run(fitting())

bot_token = '6967340345:AAGtGFDksfmPKoDng7SOsU9FZC-F517Tlxs'
ln = len(tosts)
end = time()
print(end - start)
print('bot is working')
bot = Bot(token=bot_token)
dp = Dispatcher()


@dp.message(Command(commands=['start']))
async def process_start_command(message: Message):
    await message.answer('Привет! \n Я бот, который выдаёт случайные тосты')


@dp.message(Command(commands=['help']))
async def help_command(message: Message):
    await message.answer('Напиши мне слово "тост" и я пришлю случайный тост')


@dp.message()
async def send_randomtost(message: Message):
    if str(message.text).lower() == 'тост':
        await message.answer(tosts[randrange(ln)])
    else:
        await message.answer('Неизвестная команда')
if __name__ == '__main__':
    dp.run_polling(bot)
