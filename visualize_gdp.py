import matplotlib.pyplot as plt
import seaborn as sns

def plotdata(data):

    n, bins, patches = plt.hist(data, bins=15, edgecolor='black', alpha=0.7)
    plt.savefig('gdp_barplot.png')
    plt.show()
    