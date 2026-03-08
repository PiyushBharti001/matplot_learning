import matplotlib.pyplot as plt
students_marks=[1,2,3,5,8]
subject=["hindi","maths","sanskrit","moralvalue","science"]
plt.pie(students_marks,autopct="%1.1f%%",colors=["red","yellow","green","violet","pink"],labels=subject)
plt.title("students marks data")
plt.show()
