from bs4 import BeautifulSoup

from requests import get, RequestException
from contextlib import closing
import time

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
print(all_rows[12])  
print(gdp_table)
end = [['country-name', 'gdp-per-capita']]
temp1 = []
i=1


# for j in range(1, len(all_rows)):
#     gdp_table = all_rows[j].find_all('td')
#     while len(temp1) < 2:
#         if len(gdp_table) > i:
#             if len(gdp_table[i].text) > 2:
#                 if (gdp_table[i].text[1] >= 'A' and gdp_table[i].text[1] <= 'Z'):
#                     temp1.append(gdp_table[i].text[1:])
#                     print(len(temp1))
#                 else:
#                     temp1.append(gdp_table[i].text)
#             else:
#                 temp1.append(-1)

#         i+=1
#     end.append(temp1)
#     temp = []
#     i=0
gdps = []
for cur_row in all_rows[2:]:
    
    columns = cur_row.find_all('td')
    a_tag = cur_row.find('a')
    
    if len(columns) >= 2:
        if a_tag: 
            print(a_tag.text)
            temp1.append(a_tag.text)


        gdp = columns[1].get_text(strip=True) 
        if gdp == '—':
            if len(columns) > 2:
                gdp = columns[2].get_text(strip=True) 
                if gdp == '—':
                    if len(columns) > 4:
                        gdp = columns[3].get_text(strip=True) 
                        if gdp == '—':
                            temp1.append(-1)
                            gdps.append(-1)
        if gdp != '—':
            temp1.append(gdp)
            gdps.append(gdp)

    end.append(temp1)
    temp1=[]
        # h_tag = a_tag.get('href')
        # print(h_tag)
        # end.append(WIKI_URL+h_tag)

        # print(end) 

        # print(gdp)
print(end)



print(end)
from visualize_gdp import plot1


# for i in range(len(end)):
#     if type(end[i][1]) is not int:
#         end[i][1] = int(end[i][1].replace(',', ''))
#     if end[i][1] != -1:
#         gdps.append(end[i][1])

for i in range(len(gdps)):
    gdps[i] = int(gdps[i].replace(',', ''))
        
print(gdps)

plot1(gdps)
# print(all_tables)
import csv
with open('country_gdp.csv', mode='w', newline='', encoding='utf-8') as file:
    

    writer = csv.writer(file)

    writer.writerows(end)

print("Data successfully saved to country_gdp.csv!")