import pandas as pd
import matplotlib.pyplot as plt
 

df= pd.read_csv("titanic.csv") 


plt.hist(df['Age'].dropna(), bins=10)
plt.xlabel("Age")
plt.ylabel("Number of Passengers")
plt.title("Age Distribution of Titanic Passengers")
plt.show()
