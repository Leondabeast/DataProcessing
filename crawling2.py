import requests
from bs4 import BeautifulSoup
import csv

url = "https://nos.nl/nieuws"

headers = {
    "User-Agent": "test"
}

response = requests.get(url, headers=headers)

soup = BeautifulSoup(response.content, 'html.parser')

alle_links = soup.find_all('a')

artikelen = []

for link in alle_links:
    href = link.get('href') 
    
    if href and href.startswith('/artikel/'):

        titel = link.text.strip()
        
        volledige_url = f"https://nos.nl{href}"
        

        if titel and (titel, volledige_url) not in artikelen:
            artikelen.append((titel, volledige_url))


bestandsnaam = 'nos_laatste_nieuws.csv'
with open(bestandsnaam, 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['Nieuwskop', 'Artikel URL']) 

    for titel, link_url in artikelen:
        writer.writerow([titel, link_url])

