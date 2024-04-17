import requests
from random import choice
from bs4 import BeautifulSoup
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
from threading import Thread
funny_tosts: list[str] = []
birthday_tosts: list[str] = []
parents_tosts: list[str] = []
lady_tosts: list[str] = []
love_tosts: list[str] = []
wisdom_tosts: list[str] = []
friends_tosts: list[str] = []
marriage_tosts: list[str] = []


def parsing(url: str, array: list[str]):
    page = requests.get(url)
    soup = BeautifulSoup(page.text.replace('<br />', '\n'), 'html.parser')
    if 'alcofan' in url:
        arr = []
        links = soup.find_all(class_='entry box')
        for link in links:
            for s in link.find_all('p'):
                s = s.text
                if s != '*****':
                    arr.append(s)
        array += arr[4: -2]
    else:
        links = soup.find_all(class_='text-holder')
        for link in links:
            for s in link.find_all('p'):
                array.append(s.text)


print('Собираю тосты')
jobs = []
urls = [['https://tosty.ru/veselye/page/{i}',
         funny_tosts] for i in range(1, 10)]
urls += ['https://alcofan.com/tosty-vypit-za-zhenshhin.html',
         lady_tosts],
urls += [[f'https://tosty.ru/za-lyubov/page/{i}',
         love_tosts] for i in range(1, 10)]
urls += [[f'https://tosty.ru/mudrye/page/{i}',
          wisdom_tosts] for i in range(1, 10)]
urls += [[f'https://tosty.ru/za-roditelej/page/{i}',
          parents_tosts] for i in range(1, 10)]
urls += [[f'https://tosty.ru/c/na-den-rozhdeniya/korotkie/page/{i}',
          birthday_tosts] for i in range(1, 10)]
urls += [[f'https://tosty.ru/za-druzej/page/{i}',
          friends_tosts] for i in range(1, 10)]
urls += [[f'https://tosty.ru/svadebnye/page/{i}',
          marriage_tosts] for i in range(1, 10)]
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
    await message.answer('Привет! \n Я бот, который выдаёт случайные тосты. \n'
                         'Используйте команду /help, чтобы увидеть '
                         'доступные команды')
    await message.answer('Не забудьте убедиться, что выданный Вам тост '
                         'уместен в Вашей конкретной ситуации')


@dp.message(Command(commands=['help']))
@dp.edited_message(Command(commands=['help']))
async def help_command(message: Message):
    await message.answer('Напишите команду и я пришлю: \n'
                         '/funny - весёлый тост \n'
                         '/birthday - тост для дня рождения \n'
                         '/parents - тост для родителей \n'
                         '/lady - тост для женщин/девушек \n'
                         '/love - тост за любовь \n'
                         '/wisdom - мудрый тост \n'
                         '/friends - тосты для друзей \n'
                         '/marriage - свадебный тост')


@dp.message(Command(commands='funny'))
@dp.edited_message(Command(commands='funny'))
async def process_funny_command(message: Message):
    await message.answer(choice(funny_tosts))


@dp.message(Command(commands='birthday'))
@dp.edited_message(Command(commands='birthday'))
async def process_birthday_command(message: Message):
    await message.answer(choice(birthday_tosts))


@dp.message(Command(commands='parents'))
@dp.edited_message(Command(commands='parents'))
async def process_parents_command(message: Message):
    await message.answer(choice(parents_tosts))


@dp.message(Command(commands='lady'))
@dp.edited_message(Command(commands='lady'))
async def process_lady_command(message: Message):
    await message.answer(choice(lady_tosts))


@dp.message(Command(commands='love'))
@dp.edited_message(Command(commands='love'))
async def process_love_command(message: Message):
    await message.answer(choice(love_tosts))


@dp.message(Command(commands='wisdom'))
@dp.edited_message(Command(commands='wisdom'))
async def process_wisdom_command(message: Message):
    await message.answer(choice(wisdom_tosts))


@dp.message(Command(commands='friends'))
@dp.edited_message(Command(commands='friends'))
async def process_friends_command(message: Message):
    await message.answer(choice(friends_tosts))


@dp.message(Command(commands='marriage'))
@dp.edited_message(Command(commands='marriage'))
async def process_marriage_command(message: Message):
    await message.answer(choice(marriage_tosts))


@dp.message()
@dp.edited_message()
async def unknown_command(message: Message):
    await message.answer('Неизвестная команда')
if __name__ == '__main__':
    dp.run_polling(bot)
