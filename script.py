import requests
from bs4 import BeautifulSoup as bs
import time,csv,sys
import random

headers = {
    'User-Agent': 'Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Mobile Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.9',
    'Accept-Encoding': 'gzip, deflate, br',
    'Upgrade-Insecure-Requests': '1',
    'Sec-Fetch-Site': 'none',
    'Sec-Fetch-Mode': 'navigate',
    'Sec-Fetch-User': '?1',
    'Sec-Fetch-Dest': 'document',
    'sec-ch-ua': '"Chromium";v="124", "Not-A.Brand";v="99"',
    'sec-ch-ua-mobile': '?1',
    'sec-ch-ua-platform': '"Android"',
    'Connection': 'keep-alive'
}

data_list = []

session = requests.Session()
session.headers.update(headers)
page = 1

while len(data_list) < 5000:
	if page == 1:
		url = 'https://www.brainyquote.com/topics/motivational-quotes'
	else:
		url = f'https://www.brainyquote.com/topics/motivational-quotes_{page}'
	page += 1
	print(f"downloading url:{url}")

	try:
		res = session.get(url,timeout=(10,10))
		res.raise_for_status()
		soup = bs(res.text,'html.parser')

		author_el = soup.select('.bq-aut')
		if not author_el:
			print("author data not found")
			continue

		quote_el = soup.select('.b-qt div')
		if not quote_el:
			print("quote data not found")
			continue

		for auth,qt in zip(author_el,quote_el):
			author = auth.getText().strip()
			quote = qt.getText().strip()
			data_dict ={'Author':author,'Quotes':quote}
			data_list.append(data_dict)

		with open('quotes_data.csv','w',newline='',encoding='utf-8') as file:
			file_writer = csv.DictWriter(file,['Author','Quotes'])
			file_writer.writeheader()
			file_writer.writerows(data_list)

			
		delay = random.uniform(1.5,3.5)
		time.sleep(delay)
	except requests.exceptions.ConnectionError as err:
		print("connection disconnected...")
		sys.exit()

	except Exceptuon as e:
		print(f"There is a problem:{e}")

print(f"\n\nsuccessfully completed {len(data_list)} quotes scrap")

