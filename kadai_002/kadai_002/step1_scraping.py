
import requests
from bs4 import BeautifulSoup
import re

# 取得したいウェブページのURL
url = "https://www.aozora.gr.jp/cards/000148/files/2371_13943.html"

# ウェブページの内容を取得する
response = requests.get(url)
response.encoding = response.apparent_encoding

# BeautifulSoupを使ってHTMLを解析する
soup = BeautifulSoup(response.text, 'html.parser')

# 本文が書かれている要素を探す（青空文庫の場合、div class="main_text" の中）
main_text = soup.find('div', class_='main_text')
text = main_text.get_text()

# テキストを抽出する
cleaned_text = re.sub(r'［＃.*?］', '', text)

# さらに改行も削除
cleaned_text = cleaned_text.replace('\n', '').replace('\r', '').replace('　', '')

print(cleaned_text)

# 取得したテキストを表示して確認
print(text)

# 次のステップのためにファイルに保存する（修正後）
with open('bungo_text.txt', mode='w', encoding='utf-8') as f:
    f.write(text)
