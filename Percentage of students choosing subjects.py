import matplotlib.pyplot as plt
# Data: Subjects and number of students
subjects = ['maths','physics','computer science','english','biology']
students = [25,33,12,22,43]
#create pie chart
plt.figure()
plt.pie(students,labels=subjects,autopct='%1.1f%%',startangle=90)
#Title of the chart
plt.title("Percentage of students choosing different subject",fontsize=14,fontweight="bold")
#show chart
plt.show()