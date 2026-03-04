import numpy as np
import matplotlib.pyplot as plt

n=np.arange(0,200)
x=3*np.sin(0.2*np.pi*n)


plt.stem(n,x)
plt.title("Señal discretizada IOT")
plt.xlabel("n")
plt.ylabel("x[n]")
plt.grid()
plt.show()
