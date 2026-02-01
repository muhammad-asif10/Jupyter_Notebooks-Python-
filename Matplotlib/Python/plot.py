import numpy as np
import matplotlib.pyplot as plt

# draw plot
X = np.linspace(0, 20*np.pi, 1000)
Y = np.sin(X)
# print plot
ax = plt.subplot()
ax.set_title("Plot")
ax.plot(X,Y)
plt.show()