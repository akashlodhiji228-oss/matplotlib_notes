import matplotlib.pyplot as plt 

region = ['North', 'South', 'East', 'West']

revenue = [5000, 7000, 3000, 4000]

plt.pie(revenue, labels=region, autopct='%1.1f%%', colors=['red', 'blue', 'green', 'orange'])
plt.title('Revenue by Region')
plt.show()