import subprocess, re, sys, requests, os
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from colorama import Fore, init

load_dotenv()
init(autoreset=True)

SEARCH_KEY = os.getenv('search_key')

#if len(sys.argv) == 1:
  #  print('Enter the search mode!!!\na >>> audio\nv >>> video\nc >>> channel\np >>> playlist')
   # exit()
bold = '\033[1m'
red = '\033[91m'
green = '\033[92m'
yellow = '\033[93m'
blue = '\033[94m'
endc = '\033[0m'
base_url='https://www.googleapis.com/customsearch/v1?'
raw_query = input(f'{red}{bold}Query >>> {endc}').strip().split('--')
query = raw_query[0]
file_type = []
exact_terms = []
if len(raw_query) > 1:
    for i in raw_query[1:]:
        i = i.strip()
        if '.' == i[0] and i not in file_type: file_type.append(i)
        if '=' == i[0] and i[1:] not in exact_terms: exact_terms.append(i[1:])  
params = {
    'key': SEARCH_KEY,
    'q': query,
    'cx': 'd1a209d0a30994133',
    'fileType': ','.join(file_type),
    'num': 10,
    'siteSearch': 'reddit.com, imdb.com, facebook.com, instagram.com, tiktok.com, x.com, youtube.com, rottentomatoes.com, wikipedia.org, crunchyroll.com, gamesradar.com, hulu.com, netflix.com, quora.com',
    'siteSearchFilter': 'e',
    'exactTerms': ','.join(exact_terms),
    'cr': '-countryRU'
}

def bs_parser(url):
    global soup
    response = requests.get(url)
    html_content = response.text
    soup = BeautifulSoup(html_content, 'html.parser')
  
results = requests.get(base_url, params=params).json()['items']

lst0 = [] 
for id, i in enumerate(results):
    lst0.append(i['link'])
    print(f"{red}{bold}{id} {green}==> {yellow}{i['title']} {green}==> {blue}{i['link']}{endc}")

selected_url = int(input('>>> ')) 

bs_parser(lst0[selected_url])
if lst0[selected_url] == "https://www.onepunchmanseason3.com/":
    h2_elements = soup.find_all('h2')
    lst1 = []
    for id, h2 in enumerate(h2_elements):
        lst1.append(h2.a['href'])
        print(f"{red}{bold}{id} {green}==> {yellow}{h2.text.strip()}{endc}")
    n1 = int(input('>>> '))
    bs_parser(lst1[n1])
    elements = soup.find_all(True)
    for id, el in enumerate(elements):
        if 'src' in el.attrs and '.mp4' in el['src']:
            subprocess.run(['mpv', el['src']])
else:
    subprocess.run(['google-chrome-stable', '--incognito', lst0[selected_url]])



