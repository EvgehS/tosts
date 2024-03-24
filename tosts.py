import requests
from random import randrange
from bs4 import BeautifulSoup
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
import asyncio
funny_tosts: list = []
birthday_tosts: list = []
parents_tosts: list = []
for_womens_tosts: list = []
loving_tosts: list = []


async def parsing(url, array):
    page = requests.get(url)
    soup = BeautifulSoup(page.text.replace('<br />', '\n'), 'html.parser')
    links = soup.find_all('p')
    ar = []
    for link in links:
        ar.append(link.get_text())
    if '*****' in ar:
        start_index = ar.index('*****')
        end_index = len(ar) - 1 - ar[::-1].index('*****')
        ar = ar[start_index + 1:end_index]
        while '*****' in ar:
            ar.remove('*****')
    else:
        ar = ar[2:]
    array += ar


async def fitting():
    tasks = [parsing(
        'https://alcofan.com/sbornik-smeshnyx-i-veselyx-tostov.html',
        funny_tosts)]
    tasks.append(parsing(
        'https://alcofan.com/tosty-pozdravleniya-na-den-rozhdeniya.html',
        birthday_tosts))
    tasks.append(
        parsing('https://alcofan.com/tosty-vypit-za-zhenshhin.html',
                for_womens_tosts))
    tasks.append(
        parsing('https://alcofan.com/sbornik-tostov-za-lyubov.html',
                loving_tosts))
    tasks.append(parsing('https://tosty.ru/za-roditelej/', parents_tosts))
    await asyncio.gather(*tasks)
asyncio.run(fitting())

bot_token = '6967340345:AAGtGFDksfmPKoDng7SOsU9FZC-F517Tlxs'
bot = Bot(token=bot_token)
dp = Dispatcher()
lnf = len(funny_tosts)
lnb = len(birthday_tosts)
lnp = len(parents_tosts)
lnw = len(for_womens_tosts)
lnl = len(loving_tosts)
print('bot is working')


@dp.message(Command(commands=['start']))
@dp.edited_message(Command(commands=['start']))
async def process_start_command(message: Message):
    await message.answer('Привет! \n Я бот, который выдаёт случайные тосты')


@dp.message(Command(commands=['help']))
@dp.edited_message(Command(commands=['help']))
async def help_command(message: Message):
    await message.answer('Напишите слово и я пришлю: \n'
                         '"весёлые" - весёлый тост \n'
                         '"др" - тост для дня рождения \n'
                         '"родителям" - тост для родителей \n'
                         '"дамам" - тост для женщин/девушек \n'
                         '"любовь" - тост за любовь \n')


@dp.message()
@dp.edited_message()
async def send_randomtost(message: Message):
    s = str(message.text).lower()
    if s == 'весёлые':
        await message.answer(funny_tosts[randrange(lnf)])
    elif s == 'др':
        await message.answer(birthday_tosts[randrange(lnb)])
    elif s == 'родителям':
        await message.answer(parents_tosts[randrange(lnp)])
    elif s == 'дамам':
        await message.answer(for_womens_tosts[randrange(lnw)])
    elif s == 'любовь':
        await message.answer(loving_tosts[randrange(lnl)])
    else:
        await message.answer('Неизвестная команда')
if __name__ == '__main__':
    dp.run_polling(bot)
