import pandas as pd

import matplotlib.pyplot as plt

df = pd.read_csv('netflix.csv')  

#clean data
df.dropna(subset=['title', 'rating','ratinglevel'])

#type_counts = df['rating'].value_counts()

#plt.figure(figsize=(6,4))

#plt.bar(type_counts.index, type_counts.values, color='skyblue')

#plt.title('Distribution of Netflix Titles by Rating')
#plt.xlabel('Rating')
#plt.ylabel('Count')
#plt.tight_layout()
#plt.savefig('netflix_rating_distribution.png')
#plt.show()
'''
rating_counts = df['ratinglevel'].value_counts()
plt.figure(figsize=(6,4))
plt.pie(rating_counts.values, labels=rating_counts.index, autopct='%1.1f%%', startangle=90)
plt.title('Distribution of Netflix Titles by Rating Level')
plt.axis('equal')
plt.tight_layout()
plt.savefig('netflix_rating_level_distribution.png')
plt.show()'''

ratinglevel_counts = df['ratinglevel'].value_counts()
plt.hist(ratinglevel_counts.values, bins=10, color='lightcoral', edgecolor='black')
plt.title('Distribution of Netflix Titles by Rating Level') 
plt.xlabel('Rating Level')
plt.ylabel('Count')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('netflix_rating_level_histogram.png')
plt.show()