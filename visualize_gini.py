import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df1 = pd.read_csv('country_gdp3.csv')
print(df1['population'].sum())

def plotgini(csv):
    df = pd.read_csv(csv)
    print(df.head())
    dfn = df[(df['gini'] != -1) & (df['gdp-per-capita'] != -1) & (df['population'] !=-1)]

    sns.scatterplot(data=dfn, y='gini', x='gdp-per-capita', size='population', sizes=(50,500), hue='population', alpha=0.6)
    plt.savefig('gini_gdp_scatterplot.png')
    plt.show()
