import numpy as np
import matplotlib.pyplot as plt

X = np.random.uniform(0,1,150)
Y = np.random.uniform(0,1,150)

ax = plt.subplot()
ax.scatter(X,Y)
plt.show()