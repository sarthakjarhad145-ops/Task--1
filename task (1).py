import numpy as np
import pandas as pd

import matplotlib.pyplot as plt
df= pd.read_csv("titanic.csv")


gender_counts = df['Sex'].value_counts()

plt.bar(gender_counts.index, gender_counts.values)
plt.xlabel("Gender")
plt.ylabel("Number of Passengers")
plt.title("Distribution of Gender in Titanic Dataset")
plt.show()
