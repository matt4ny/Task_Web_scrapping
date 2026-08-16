pip install requests beautifulsoup4

import requests
from bs4 import BeautifulSoup

KEYWORDS = ['дизайн', 'фото', 'web', 'python']

url = 'https://habr.com/ru/articles/'

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36'
}

def parse_habr():
    response = requests.get(url, headers=headers)
    
    if response.status_code != 200:
        print(f"Ошибка при доступе к странице: {response.status_code}")
        return

    soup = BeautifulSoup(response.text, 'html.parser')

    articles = soup.find_all('article')

    for article in articles:
        preview_text = article.text.lower()
        
        if any(keyword.lower() in preview_text for keyword in KEYWORDS):
            
            title_tag = article.find('h2')
            if not title_tag:
                continue
                
            link_tag = title_tag.find('a')
            title = link_tag.text.strip()
            
            link = link_tag['href']
            if link.startswith('/'):
                link = f"https://habr.com{link}"
            
            time_tag = article.find('time')
            if time_tag and 'title' in time_tag.attrs:
                date = time_tag['title']
            elif time_tag:
                date = time_tag.text.strip()
            else:
                date = "Дата неизвестна"
            
            print(f"{date} – {title} – {link}")

if __name__ == '__main__':
    parse_habr() 