import matplotlib.pyplot as plt
import numpy as np

X = np.linspace(0, 20*np.pi, 1000)
Y = np.sin(X)
plt.xlabel("X")
plt.ylabel("Y")
plt.title("Graph")
plt.plot(X, Y)
plt.show()