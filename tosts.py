import requests
from random import randrange
from lxml import html
tosts = []
for i in ['', 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]:
    url = f'https://pozdravok.com/toast/korotkie/{i}.htm'.replace('.htm', '')
    page = requests.get(url)
    tree = html.fromstring(page.content)
    a = list(tree.xpath('//p/text()'))
    for z in a:
        tosts.append(z.replace('\xa0', ' '))
print(tosts)
