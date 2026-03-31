import requests
from bs4 import BeautifulSoup

URL='https://www.thehindu.com/news/'
response = requests.get(URL)
print("The response code is: ", response)
soup = BeautifulSoup(response.text, 'html.parser')
headlines = soup.find_all('h3')
for headline in headlines:
    print(headline.text)


