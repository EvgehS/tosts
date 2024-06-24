import json
from collections import defaultdict
import requests
from bs4 import BeautifulSoup
from threading import Thread
tosts = defaultdict(list)


def parsing(url: str, type: str):
    page = requests.get(url)
    soup = BeautifulSoup(page.text.replace('<br />', '\n'), 'html.parser')
    if 'alcofan' in url:
        arr = []
        links = soup.find_all(class_='entry box')
        for link in links:
            for s in link.find_all('p'):
                s = s.text
                if s != '*****':
                    arr.append(s.lstrip().rstrip())
        tosts[type] = arr[4: -2]
    else:
        links = soup.find_all(class_='text-holder')
        for link in links:
            for s in link.find_all('p'):
                tosts[type].append(s.text.lstrip().rstrip())


jobs = []
urls = [[f'https://tosty.ru/veselye/page/{i}',
         'funny_tosts'] for i in range(1, 10)]
urls += ['https://alcofan.com/tosty-vypit-za-zhenshhin.html',
         'lady_tosts'],
urls += [[f'https://tosty.ru/za-lyubov/page/{i}',
         'love_tosts'] for i in range(1, 10)]
urls += [[f'https://tosty.ru/mudrye/page/{i}',
          'wisdom_tosts'] for i in range(1, 10)]
urls += [[f'https://tosty.ru/za-roditelej/page/{i}',
          'parents_tosts'] for i in range(1, 10)]
urls += [[f'https://tosty.ru/c/na-den-rozhdeniya/korotkie/page/{i}',
          'birthday_tosts'] for i in range(1, 10)]
urls += [[f'https://tosty.ru/za-druzej/page/{i}',
          'friends_tosts'] for i in range(1, 10)]
urls += [[f'https://tosty.ru/svadebnye/page/{i}',
          'marriage_tosts'] for i in range(1, 10)]
for ur, arr in urls:
    process = Thread(target=parsing, args=(ur, arr))
    jobs.append(process)
    process.start()
for proc in jobs:
    proc.join()
with open('data/tosts.json', 'w') as file:
    json.dump(tosts, file)
