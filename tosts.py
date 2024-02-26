import requests
from random import randrange
from lxml import html
tosts = []
for i in range(2, 13):
    page = requests.get(f'https://pozdravok.com/toast/korotkie/{i}.htm')
    tree = html.fromstring(page.content)
    a = tree.xpath('//p/text()')
    for z in a:
        tosts.append(z.replace('\xa0', ' '))
print(tosts)
