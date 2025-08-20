from bs4 import BeautifulSoup
import requests
url = "https://medium.com"
response = requests.get(url)
soup = BeautifulSoup(response.text,'html.parser')
titles = soup.find_all('h2')
for title in titles:
    print(title.text)