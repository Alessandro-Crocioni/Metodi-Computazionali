import argparse
import matplotlib.pyplot as plt
import numpy as np
from   scipy import integrate
import pandas as pd

def my_derivative_vh(xx, yy, nh):

    xx = np.asarray(xx)
    yy = np.asarray(yy)

    dd = yy[nh:] - yy[:-nh]
    hh = xx[nh:] - xx[:-nh]
    for ih in range(int(nh/2)):
        dd = np.append(yy[nh-ih-1]-yy[0], dd)
        dd = np.append(dd, yy[-1]-yy[-(nh-ih)])
    
        hh = np.append(xx[nh-ih-1]-xx[0], hh)
        hh = np.append(hh, xx[-1]-xx[-(nh-ih)])
    
    return dd/hh



file_name = "oscilloscope.csv"
mydf = pd.read_csv(file_name)

#Costruzione grafici dei due canali
time = mydf["time"]
sign1 = mydf["signal1"]
sign2 = mydf["signal2"]
plt.figure()
plt.plot(time, sign1, color = "red", label = "canale 1")
plt.plot(time, sign2, color = "blue", label = "canale 2")
plt.title("Segnali Oscilloscopio")
plt.legend()


#Calcolo delle derivate del segnale 1 & 2 con metodo della differenza centrale
grad1 = np.gradient(sign1, time)
grad2 = np.gradient(sign2, time)
plt.figure()
plt.plot(time, grad1, color = "red", label = "canale 1")
plt.plot(time, grad2, color = "blue", label = "canale 2")
plt.title("Derivata del segnale")
plt.legend()


der = my_derivative_vh(time, sign1, 10)
plt.figure()
plt.plot(time[:len(der)], der, color = "red", label = "canale1")
plt.title("Derivata del segnale")
plt.legend()
plt.show()
