import numpy as np
import matplotlib.pyplot as plt

X = np.arange(10)
Y = np.random.uniform(1, 10, 10)

ax = plt.subplot()
ax.bar(X,Y)
plt.show()