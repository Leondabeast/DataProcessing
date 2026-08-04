from bs4 import BeautifulSoup

from requests import get, RequestException
from contextlib import closing
import time
from visualize_gdp import plotdata
import csv

def simple_get(url, max_retries=3):
    """
    Attempts to get the content at `url` by making an HTTP GET request.
    If the content-type of response is some kind of HTML/XML, return the
    text content, otherwise return None.
    Retry up to `max_retries` times on HTTP errors with a 1-second delay.
    """
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 6.1; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/56.0.2924.76 Safari/537.36'
        }
        for _ in range(max_retries):
            with closing(get(url, stream=True, headers=headers)) as resp:
                if is_good_response(resp):
                    return resp.content
                else:
                    print(f"Recieved a HTTP {resp.status_code} ERROR for {url}.")
                    print("Retrying in 1 second...")
                    time.sleep(1)
        print("-------------------------------------")
        print(f"Retrieving {url} FAILED. Visit this URL in your browser to confirm correctness.")
        print("-------------------------------------")
        return None
    except RequestException as e:
        print(f"The following error occurred during HTTP GET request to {url}: {str(e)}")
        return None

def is_good_response(resp):
    """
    Returns true if the response seems to be HTML, false otherwise.
    """
    content_type = resp.headers['Content-Type'].lower()
    return (resp.status_code == 200
            and content_type is not None
            and content_type.find('html') > -1)

WIKI_URL = 'https://spcourse.github.io/wiki/'

html = simple_get(WIKI_URL)
dom = BeautifulSoup(html, 'html.parser')
title = dom.find('header', {'class': 'mw-body-header'})
print(title.text)

all_tables = dom.find_all('tbody')  # get all tables in the website
gdp_table = all_tables[1]           # second table in the site
all_rows = gdp_table.find_all('tr') # get all rows


def get_gdp(cell):
    text_inside = cell.text.strip()

    text_inside = text_inside.replace('—', '')
    text_inside = text_inside.replace('-', '')

    found_a_number = False
    for character in text_inside:
        if character.isdigit():
            found_a_number = True
            break 

    if found_a_number == True:
        gdp_value = text_inside
        return True, gdp_value
    return False, 0


def clean_and_visualize(final_data):
    gdps = []
    for i in range(len(final_data)):
        if type(final_data[i][1]) is not int:
            final_data[i][1] = int(final_data[i][1].replace(',', ''))
        if final_data[i][1] != -1:
            gdps.append(final_data[i][1])
        
    plotdata(gdps)


def add_links_and_clean(final_data):
    if len(all_tables) > 1:
        gdp_table = all_tables[1] 

        tags = gdp_table.find_all('a')

        full_links = []

        for tag in tags:
            href = tag.get('href')
            if href:

                absolute_url = "https://spcourse.github.io/wiki/" + href
                full_links.append(absolute_url)
    end = [['country-name','gdp-per-capita','country-link']] # Voor csv bestand colomnamen
    
    for i in range(len(final_data)):
        final_data[i][1] = int(final_data[i][1].replace(',', ''))
        final_data[i].append(full_links[i])
        end.append(final_data[i])
    final_data = end
    return final_data


def save_as_csv(final_data):
    with open('country_gdp2.csv', mode='w', newline='', encoding='utf-8') as file:
        

        writer = csv.writer(file)

        writer.writerows(final_data)

        print("Data successfully saved to country_gdp2.csv!")
    

final_data = []
numfound = False

minimumlength = 2


for row in all_rows[1:]:
    cells = row.find_all('td')


    if len(cells) < minimumlength:
        continue
    

    first_column = cells[0]
    country_name = first_column.text.strip()
    

    if len(country_name) > minimumlength:
        second_character = country_name[1]
        
        if second_character.isupper():

            country_name = country_name[1:] 

    gdp_value = -1 

    for cell in cells[1:]:
        numfound, gdp_value = get_gdp(cell)
        if numfound:
            numfound = False
            break
          
    row_result = [country_name, gdp_value]
    final_data.append(row_result)


final_data = add_links_and_clean(final_data)


save_as_csv(final_data)


