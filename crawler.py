import pandas as pd
from bs4 import BeautifulSoup


import time
from scraper2 import simple_get
from visualize_gini import plotgini

df = pd.read_csv('country_gdp2.csv')

print(df)
links = df['country-link']


ginilist = []
poplist = []


def find_gini_cof(row):
    data1 = ''
    header_text = ''
    header = row.find("th")
    data = row.find("td")
    pop = ''
    foundgini = False
    foundpop = False
    gini = ''

    header = row.find("th")
    data = row.find("td")

    if header and data:
        header_text = header.text
        data_text = data.text.strip()

        if len(data_text) > 0:
            if data_text[0] != '(':
                data1 = data_text.split(" ")[0]
            else:
                data1 = data_text.split(" ")[1]
                data1 = data1[data1.find(")") + 1:]

        data1 = data1.split('l')[0]

    if '[' in data1:
        data1 = data1[:data1.find("[")]
    if ')' in data1:
        data1 = data1[:data1.find("(")]

    if "Population" in header_text and 'Population ' not in header_text:
        pop = data1
            
        foundpop = True
            
    if "Gini coefficient" in header_text:
        gini = data1
        foundgini = True

    return pop, foundpop, gini, foundgini


def refactorpopulation(pop):
    if '.' in pop:
        decpoints = len(pop) - (pop.find('.') +1)
        pop = int(pop.replace('.', ''))
        pop = pop* 10**(6-decpoints)
    else:
        pop = int(pop.replace(',', ''))
    return pop


for i in range(len(df)):
    
    link = links[i]
    
    print(link)
    html = simple_get(link)
    dom = BeautifulSoup(html, 'html.parser')


    all_rows = dom.find_all('tr') 
    gini = ''
    pop = ''
    foundgini = False
    foundpop = False
    for row in all_rows:
        

        pop1, foundpop1, gini1, foundgini1 = find_gini_cof(row)
        
        if foundpop1:
            pop = pop1
            foundpop = True
            
        if foundgini1:
            gini = gini1
            foundgini = True
    
    
    if gini != '':
        foundgini = True
    if pop != '':
        foundpop = True
    
    if gini == 'N/A':
        foundgini = False
    if gini == 'NA':
        foundgini = False
    

    if foundgini and foundpop:
        pop = refactorpopulation(pop)
        ginilist.append(float(gini))
        poplist.append(pop)
    
    elif foundgini:
        ginilist.append(float(gini))
        poplist.append(-1)

    elif foundpop:
        pop = refactorpopulation(pop)
        ginilist.append(-1)
        poplist.append(pop)

    else:
        ginilist.append(-1)
        poplist.append(-1)
    
    foundgini = False
    foundpop = False
    pop= ''
    gini = ''
    

df['population'] = poplist
df['gini'] = ginilist

df.to_csv('country_gdp3.csv')

plotgini('country_gdp3.csv')