'''\import matplotlib.pyplot as plt

product = ['A', 'B', 'C', 'D']

sales = [1000, 1500, 800, 1200]

plt.bar(product, sales, color=['red', 'blue', 'green', 'orange'], label='Sales')
plt.title('Sales by Product')
plt.xlabel('Product')
plt.ylabel('Sales')
plt.legend()
plt.show()

import matplotlib.pyplot as plt

product = ['A', 'B', 'C', 'D']
sales = [1000, 1500, 800, 1200]

plt.barh(product, sales, label='Sales')  # vertical bars
plt.title('Sales by Product')
plt.xlabel('Product')
plt.ylabel('Sales')
plt.legend()

plt.show()'''