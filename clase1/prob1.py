import numpy as np
import matplotlib.pyplot as plt
f_real=120
fs_correcto=240
fs_malo=120

t=np.linspace(0,0.05,1000) #gridas
senal=np.sin(2*np.pi*f_real*t)

#muestreo de manera correcta o montaje a 240hz
n1=np.arange(0,0.05,1/fs_correcto)
muestra1=np.sin(2*np.pi*f_real*n1)

#muestreo de manera incorrecta o montaje a 120hz
n2=np.arange(0,0.05,1/fs_malo)
muestra2=np.sin(2*np.pi*f_real*n2)

plt.figure()
plt.plot(t,senal)
plt.stem(n1,muestra1)
plt.title("muestreo correcto")
plt.show()
