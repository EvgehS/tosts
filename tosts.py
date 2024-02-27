import requests
from random import randrange
from bs4 import BeautifulSoup
tosts: list = []


def parsing(gt):
    soup = BeautifulSoup(gt.text, 'html.parser')
    links = soup.find_all('p')
    for link in links:
        link = str(link)
        link = BeautifulSoup(link.replace('<br/>', '\n'), 'html.parser')
        tosts.append(link.get_text())


page = requests.get('https://pozdravok.com/toast/korotkie/')
parsing(page)
i = 1
while True:
    i += 1
    page = requests.get(f'https://pozdravok.com/toast/korotkie/{i}.htm')
    if page.status_code == 404:
        break
    parsing(page)

offset = -2
timeout = 60
token = '6967340345:AAGtGFDksfmPKoDng7SOsU9FZC-F517Tlxs'
api_url = 'https://api.telegram.org/bot'
ln = len(tosts)
print('bot is working')
while True:
    update = requests.get(
        f'{api_url}{token}/getUpdates?offset={offset+1}&\
            timeout={timeout}').json()
    if update['result']:
        chat_id = update['result'][0]['message']['from']['id']
        offset = update['result'][0]['update_id']
        tost_num = randrange(ln)
        text = tosts[tost_num]
        requests.get(
            f'{api_url}{token}/sendMessage?chat_id={chat_id}&text={text}')
