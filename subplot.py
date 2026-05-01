import matplotlib.pyplot as plt 
x = [1, 2, 3, 4, 5]
y = [2, 3, 5, 7, 11]

plt.subplot(1, 2, 1)  
plt.plot(x,y)
# 1 rows, 2 column, first subplot

plt.subplot(1, 2, 2)
plt.bar(x,y)

plt.title('Bar Chart')


plt.show() 