import random
import requests

import time
import re

for page in range(1,11):
    resp = requests.get('https://movie.douban.com/top250?start={}&filter='.format((page-1)*25), 
                        headers={ 'User-Agent': 'Mozilla/5.0' }
                        #,
                        #设置代理`
                        #proxies={ 'http': 'http://
                        )
    
    pattern = re.compile(r'<span class="title">([^&]*?)</span>')
    titles = pattern.findall(resp.text)

    pattern2 = re.compile(r'<span class="rating_num".*?>(.*?)</span>')
    ratings = pattern2.findall(resp.text)

    for title, rating in zip(titles, ratings):
        print(title, rating)

    time.sleep(random.randint(1, 3))