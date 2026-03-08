import matplotlib.pyplot as plt
import pandas as pd
df=pd.read_csv("output.csv")

df.plot(kind="scatter",x='days',title='Mela Sales Report',color=["red","green","purple"],linestyle="--",linewidth=.5)
#set title and set ylabel
plt.ylabel('Sales in Rs')
plt.xlabel('days')
plt.legend()
plt.show()