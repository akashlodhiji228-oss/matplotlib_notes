import matplotlib.pyplot as plt 

plt.scatter([1,2,3], [50,55,60], color='Blue', label='Class A')
plt.scatter([1,4,5], [45,50,52], color='Red', label='Class B')
plt.xlabel('Hours Studied')
plt.ylabel('Exam Scores')
plt.title('Comparison of Exam Scores between Class A and Class B')
plt.legend()
plt.grid(True)
plt.show()