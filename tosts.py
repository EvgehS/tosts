import requests
from random import choice
from bs4 import BeautifulSoup
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
from threading import Thread
funny_tosts: list = []
birthday_tosts: list = []
parents_tosts: list = []
for_womens_tosts: list = []
loving_tosts: list = []
mydrye: list = []


def parsing(url: str, array: list):
    page = requests.get(url)
    soup = BeautifulSoup(page.text.replace('<br />', '\n'), 'html.parser')
    if 'alcofan' in url:
        links = soup.find_all(class_='entry box')
        for link in links:
            for s in link.find_all('p'):
                s = s.text
                if s != '*****':
                    array.append(s)
        array = array[3: -2]
    else:
        links = soup.find_all(class_='text-holder')
        for link in links:
            for s in link.find_all('p'):
                array.append(s.text)


print('Собираю тосты')
jobs = []
urls = [['https://alcofan.com/sbornik-smeshnyx-i-veselyx-tostov.html',
         funny_tosts],
        ['https://alcofan.com/tosty-vypit-za-zhenshhin.html',
         for_womens_tosts],
        ['https://alcofan.com/sbornik-tostov-za-lyubov.html',
         loving_tosts]]
urls += [[f'https://tosty.ru/mudrye/page/{i}', mydrye] for i in range(1, 8)]
urls += [[f'https://tosty.ru/za-roditelej/page/{i}', parents_tosts]
         for i in range(1, 8)]
urls += [[f'https://tosty.ru/c/na-den-rozhdeniya/korotkie/page/{i}',
          birthday_tosts] for i in range(1, 8)]
for ur, arr in urls:
    process = Thread(target=parsing, args=(ur, arr))
    jobs.append(process)
    process.start()
for proc in jobs:
    proc.join()

bot_token = '6967340345:AAGtGFDksfmPKoDng7SOsU9FZC-F517Tlxs'
bot = Bot(token=bot_token)
dp = Dispatcher()
print('Тосты собраны')
print('Бот работает')


@dp.message(Command(commands=['start']))
@dp.edited_message(Command(commands=['start']))
async def process_start_command(message: Message):
    await message.answer('Привет! \n Я бот, который выдаёт случайные тосты')
    await message.answer('Не забудьте убедиться, что выданный Вам тост '
                         'уместен в Вашей конкретной ситуации')


@dp.message(Command(commands=['help']))
@dp.edited_message(Command(commands=['help']))
async def help_command(message: Message):
    await message.answer('Напишите слово и я пришлю: \n'
                         '"весёлый" - весёлый тост \n'
                         '"др" - тост для дня рождения \n'
                         '"родителям" - тост для родителей \n'
                         '"дамам" - тост для женщин/девушек \n'
                         '"любовь" - тост за любовь \n'
                         '"мудрый" - мудрый тост \n')


@dp.message()
@dp.edited_message()
async def send_randomtost(message: Message):
    s = str(message.text).lower()
    if s == 'весёлый' or s == 'веселый':
        await message.answer(choice(funny_tosts))
    elif s == 'др':
        await message.answer(choice(birthday_tosts))
    elif s == 'родителям':
        await message.answer(choice(parents_tosts))
    elif s == 'дамам':
        await message.answer(choice(for_womens_tosts))
    elif s == 'любовь':
        await message.answer(choice(loving_tosts))
    elif s == 'мудрый':
        await message.answer(choice(mydrye))
    else:
        await message.answer('Неизвестная команда')
if __name__ == '__main__':
    dp.run_polling(bot)
