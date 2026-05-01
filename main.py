import matplotlib.pyplot as plt
'''
x = [1, 2, 3, 4, 5,6,7,8,9,10]
y = [4,4,2,7,5,5,1,6,3,4]

plt.plot(x, y)
plt.title('Shop Sales Over Time')
plt.xlabel('Time')
plt.ylabel('Sales')
plt.show()

x = [1, 2, 3, 4, 5,6,7,8,9,10]
y = [4,4,2,5,5,8,1,6,9,8]

plt.plot(x, y)
plt.title('Heart Rate Over Time')
plt.xlabel('Time')
plt.ylabel('Heart Rate')
plt.show()
'''

month = [1, 2, 3, 4]
sales = [100, 150, 200, 250]

plt.plot(month, sales,color='blue', linestyle='dashed', marker='o', label='Sales')

plt.show()