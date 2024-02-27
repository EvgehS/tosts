import requests
from random import randrange
from lxml import html
tosts = []
page = requests.get('https://pozdravok.com/toast/korotkie/')
tree = html.fromstring(page.content)
a = list(tree.xpath('//p/text()'))
for z in a:
    tosts.append(z.replace('\xa0', ' '))
i = 2
while True:
    url = f'https://pozdravok.com/toast/korotkie/{i}.htm'
    page = requests.get(url)
    if page.status_code == 404:
        break
    tree = html.fromstring(page.content)
    a = list(tree.xpath('//p/text()'))
    for z in a:
        tosts.append(z.replace('\xa0', ' '))
    i += 1
offset = -2
timeout = 60
token = '6967340345:AAGtGFDksfmPKoDng7SOsU9FZC-F517Tlxs'
api_url = 'https://api.telegram.org/bot'
ln = len(tosts)
print('work')
while True:
    update = requests.get(f'{api_url}{token}/getUpdates?offset={offset+1}&timeout={timeout}').json()
    if update['result']:
        chat_id = update['result'][0]['message']['from']['id']
        offset = update['result'][0]['update_id']
        tost_num = randrange(ln)
        text = tosts[tost_num]
        print(text)
        requests.get(f'{api_url}{token}/sendMessage?chat_id={chat_id}&text={text}')
