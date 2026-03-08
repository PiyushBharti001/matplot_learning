import pandas as pd 
import matplotlib.pyplot as plt
data={
    "Name":["x","y","z"],
    "hieght":[5,6,7],
    "weight":[50,60,70]
}
df=pd.DataFrame(data)
df.plot(kind="bar",x="Name", color=["red","blue"],title="Students details")
plt.show()