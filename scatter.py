import matplotlib.pyplot as plt 

hours_studies = [ 1,2,3,4,5,6,7,8,]

exam_scores = [ 50,55,60,65,70,75,80,85]

plt.scatter(hours_studies, exam_scores, color='blue', marker="o", label='Students Data')

plt.xlabel('Hours Studied')
plt.ylabel('Exam Scores')   
plt.title('Hours Studied vs Exam Scores')
plt.legend()
plt.grid()
plt.show()
