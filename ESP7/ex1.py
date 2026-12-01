import pandas as pd
import math
import numpy as np
import matplotlib.pyplot as plt
import scipy as sp
from scipy import optimize

df = pd.read_csv('http://opendata.cern.ch/record/5203/files/Jpsimumu.csv')

def massa_invariante(E1, E2, px1, py1, pz1, px2, py2, pz2):
    ris = np.sqrt((E1 + E2)**2 - ((px1+px2)**2 + (py1+py2)**2 + (pz1+pz2)**2))
    return ris

def gauss_pol1(x, A, m, sigma, p1, p0):
    f1 = A * np.exp(-((x - m) ** 2) / (2 * sigma**2)) + p1 * x + p0
    return f1

def gauss_pol2(x, A1, A2, m, sigma1, sigma2, p1, p0):
    f2 = (A1 * np.exp(-((x - m)**2)/(2*(sigma1**2)))) + (A2 * np.exp(-((x - m)**2)/(2*(sigma2**2)))) + p1 * x + p0
    return f2



#Rappresentazione dei dati con istogramma
massa_inv = massa_invariante(df["E1"], df["E2"], df["px1"], df["py1"], df["pz1"], df["px2"], df["py2"], df["pz2"])

plt.hist(massa_inv, bins=100, color="red", edgecolor="black", range= (min(massa_inv), max(massa_inv)))
plt.title("Dati totali")
plt.xlabel("Massa invariante")
plt.savefig("Dati_Generali")
#plt.show()



#Rappresentazione del solo picco principale con istogramma
condizione = (massa_inv > 2.8) & (massa_inv < 3.5)
dfpicco = df[condizione].copy()
massa_inv_picco =  massa_invariante(dfpicco["E1"], dfpicco["E2"], dfpicco["px1"], dfpicco["py1"], dfpicco["pz1"], dfpicco["px2"], dfpicco["py2"], dfpicco["pz2"])
n, bins, p = plt.hist(massa_inv_picco, bins=100, color="red", edgecolor="black", range= (min(massa_inv_picco), max(massa_inv_picco)))
plt.title("Zoom sul picco principale")
plt.xlabel("Massa invariante")
plt.savefig("Dati_ZoomPicco")
#plt.show()


#Si svolge il fit con la gaussiana sommata al polinomio di grado 1 ...
error_bin = np.sqrt(n)
arrx = 0.5 * (bins[:-1] + bins[1:])
paramse, paramse_covariance = optimize.curve_fit(gauss_pol1, arrx, n, sigma = error_bin, absolute_sigma = True, p0 = [1500, 3.1, 0.04, 0, 100])
xtest = np.linspace(min(massa_inv_picco), max(massa_inv_picco), 1000)
ytest = gauss_pol1(arrx, paramse[0], paramse[1], paramse[2], paramse[3], paramse[4])



plt.close("all")
#Rappresentazione del grafico con fit-istogramma, scarto e scarto normalizzato
scarto = n - ytest
scarto_norm = scarto/error_bin
fig1, axes = plt.subplots(
    3, 1,
    sharex=True,
    figsize=(8, 8),
    gridspec_kw={"height_ratios": [3, 1.5, 1.5]}
)
axes[0].errorbar(arrx, ytest, marker = "o", yerr=error_bin)
axes[0].hist(massa_inv_picco, bins=100, color="red", edgecolor="black", range= (min(massa_inv_picco), max(massa_inv_picco)))
axes[0].set_title("Fit FUNZIONE 1")
axes[0].grid(True)
axes[1].plot(arrx, scarto, color="lightblue")
axes[1].set_title("Scarto")
axes[1].grid(True)
axes[2].plot(arrx, scarto_norm, color="lightblue")
axes[2].set_title("Scarto Normalizzato sull'errore")
axes[2].grid(True)
plt.savefig("Fit FUNZIONE 1")
plt.show()


#Si ripropone lo stesso procedimento con un altra funzione...

paramse2, paramse_covariance2 = optimize.curve_fit(gauss_pol2, arrx, n, sigma = error_bin, absolute_sigma = True, p0 = [1500, 500, 3.1, 0.04, 0.01, 0, 100])
xtest2 = np.linspace(min(massa_inv_picco), max(massa_inv_picco), 1000)
ytest2 = gauss_pol2(arrx, paramse2[0], paramse2[1], paramse2[2], paramse2[3], paramse2[4], paramse2[5], paramse2[6])

scarto2 = n - ytest2
scarto_norm2 = scarto/error_bin
fig2, axes = plt.subplots(
    3, 1,
    sharex=True,
    figsize=(8, 8),
    gridspec_kw={"height_ratios": [3, 1.5, 1.5]}
)
axes[0].errorbar(arrx, ytest2, marker = "o", yerr=error_bin)
axes[0].hist(massa_inv_picco, bins=100, color="red", edgecolor="black", range= (min(massa_inv_picco), max(massa_inv_picco)))
axes[0].set_title("Fit FUNZIONE 2")
axes[0].grid(True)
axes[1].plot(arrx, scarto2, color="lightblue")
axes[1].set_title("Scarto")
axes[1].grid(True)
axes[2].plot(arrx, scarto_norm2, color="lightblue")
axes[2].set_title("Scarto Normalizzato sull'errore")
axes[2].grid(True)
plt.savefig("Fit FUNZIONE 2")
plt.show()



#Scrittura dei paramentri e stima del chi-quadro
chi2_1 = np.sum((ytest - n)**2 /n)
chi2_2 = np.sum((ytest2 - n)**2 /n)
grad_liberta_1 = len(arrx) - len(paramse)
grad_liberta_2 = len(arrx) - len(paramse2)
print(' --- Parametri FUNZIONE 1 ---------------------------------------------------------')
print('     A = {:3.0f} +- {:1.0f}'.format(paramse[0],  math.sqrt(paramse_covariance[0,0])) ) 
print('     m = {:3.1f} +- {:1.1f}'.format(paramse[1],  math.sqrt(paramse_covariance[1,1])) )
print('     s = {:3.0f} +- {:1.0f}'.format(paramse[2],  math.sqrt(paramse_covariance[2,2])) ) 
print('     p1 = {:3.1f} +- {:1.1f}'.format(paramse[3], math.sqrt(paramse_covariance[3,3])) )
print('     p0 = {:3.0f} +- {:1.0f}'.format(paramse[4], math.sqrt(paramse_covariance[4,4])) ) 
print("------------------------------------------------------------------------------------")
print(' --- Parametri FUNZIONE 2 ---------------------------------------------------------')
print('     A1 = {:3.0f} +- {:1.0f}'.format(paramse2[0], math.sqrt(paramse_covariance2[0,0]))) 
print('     A2 = {:3.0f} +- {:1.0f}'.format(paramse2[1], math.sqrt(paramse_covariance2[1,1])))
print('     m = {:3.1f} +- {:1.1f}'.format(paramse2[2],  math.sqrt(paramse_covariance2[2,2])) )
print('     s1 = {:3.0f} +- {:1.0f}'.format(paramse2[3], math.sqrt(paramse_covariance2[3,3])) ) 
print('     s2 = {:3.0f} +- {:1.0f}'.format(paramse2[4], math.sqrt(paramse_covariance2[4,4])) ) 
print('     p1 = {:3.1f} +- {:1.1f}'.format(paramse2[5], math.sqrt(paramse_covariance2[5,5])) )
print('     p0 = {:3.0f} +- {:1.0f}'.format(paramse2[6], math.sqrt(paramse_covariance2[6,6])) ) 
print("------------------------------------------------------------------------------------")
print ("Chi quadro FUNZIONE 1: ", chi2_1, " ----- ", "Gradi di libertà: ", grad_liberta_1, " ----- ", "Chi quadro ridotto: ", chi2_1/grad_liberta_1)
print ("Chi quadro FUNZIONE 2: ", chi2_2, " ----- ", "Gradi di libertà: ", grad_liberta_2, " ----- ", "Chi quadro ridotto: ", chi2_2/grad_liberta_2)