import argparse
import matplotlib.pyplot as plt
import numpy as np
from scipy import integrate


# 1. Definizione i potenziali
def pot_anarmonico_6(x, k=1.0):
  return k * (x**6)


def pot_armonico(x, k=1.0):
  return k * (x**2)


def pot_anarmonico_4(x, k=1.0):
  return k * (x**4)


def pot_custom(x, k=1.0):
  return k * (np.abs(x) ** 1.5)


# Funzione per calcolare il periodo T per un dato x_0
def calcola_periodo(x0_val, pot_func, m=1.0, N_punti=1000):
  # Usiamo un epsilon piccolissimo per evitare lo zero sia all'inizio che alla fine
  epsilon = 1e-5
  if x0_val <= epsilon:
    return 0.0

  # Integriamo da epsilon fino a (x0_val - epsilon) per evitare le singolarità agli estremi
  x_integ = np.linspace(epsilon, x0_val - epsilon, N_punti)

  V_0 = pot_func(x0_val)
  V_x = pot_func(x_integ)

  diff = V_0 - V_x
  diff[diff < 0] = (
      0  # Per sicurezza, evita numeri negativi dovuti a errori numerici
  )

  integrando = 1.0 / np.sqrt(diff)
  integrale = integrate.simpson(integrando, x=x_integ)

  T = np.sqrt(8 * m) * integrale
  return T


def main():
  # 5. Configurazione di argparse per scegliere il potenziale
  parser = argparse.ArgumentParser(
      description=( "Calcolo del periodo di un oscillatore con diversi potenziali." ))
  parser.add_argument("-p","--potenziale",type=str,default="6",choices=["2", "4", "6", "custom"],help=("Scegli il tipo di potenziale: '2' (armonico x^2), '4' (x^4), '6' (x^6), 'custom' (|x|^1.5)"))
  args = parser.parse_args()


  if args.potenziale == "2":
    pot_func = pot_armonico
    nome_pot = "Armonico V(x) = k x^2"
  elif args.potenziale == "4":
    pot_func = pot_anarmonico_4
    nome_pot = "Anarmonico V(x) = k x^4"
  elif args.potenziale == "custom":
    pot_func = pot_custom
    nome_pot = "Custom V(x) = k |x|^(3/2)"
  else:
    pot_func = pot_anarmonico_6
    nome_pot = "Anarmonico V(x) = k x^6"

  print(f"-> Analisi in corso per il potenziale: {nome_pot}")

  
  x0_array = np.linspace(0.1, 5.0, 100)
  T_array = [calcola_periodo(x0, pot_func) for x0 in x0_array]

 
  plt.figure(figsize=(8, 5))
  plt.plot(x0_array, T_array, label=f"Periodo T ({nome_pot})", color="b")
  plt.xlabel("Punto di partenza $x_0$")
  plt.ylabel("Periodo $T$")
  plt.title(f"Andamento del Periodo - {nome_pot}")
  plt.grid(True)
  plt.legend()
  plt.show()


if __name__ == "__main__":
  main()



