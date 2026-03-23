import matplotlib.pyplot as plt
import numpy as np
from scipy.signal import savgol_filter
from caida_libre_autogiro.ajuste import ajuste

# ------------------ LECTURA ------------------
datos = np.genfromtxt(
    "Cansat_sensores.txt",
    delimiter=",",
    dtype=float,
    invalid_raise=False
)

datos = datos[~np.isnan(datos).any(axis=1)]

# ------------------ VARIABLES ------------------
t_s = datos[:, 0] / 1000000        # tiempo [s]
x = datos[:, 6]                 # altura [m]
p = datos[:, 4]                 # presión
T = datos[:, 5]                 # temperatura

# ------------------ FILTRADO ------------------
window = min(51, len(x)//2 * 2 - 1)
x_f = savgol_filter(x, window_length=window, polyorder=3)
dx = np.gradient(x)
print (dx)
plt.plot(x_f ,t_s, label="posicion contra tiempo")
plt.xlabel("posicion")
plt.ylabel("tiempo")
plt.grid()
plt.legend()
plt.show()
# ------------------ VELOCIDAD ------------------
v = np.gradient(x, t_s)


# ------------------ VELOCIDAD TERMINAL ------------------
mask = t_s > 0.6 * t_s.max()
v_terminal, cov = ajuste(t_s[mask], v[mask])
v_terminal = np.atleast_1d(v_terminal)[0]
v_terminal = -v_terminal
# ------------------ GRAFICA ------------------
plt.plot(t_s, v, label="v(t)")
plt.hlines(
    v_terminal,
    t_s.min(), t_s.max(),
    linestyles="--",
    color="red",
    linewidth=2,
    label=f"vₜ = {v_terminal:.2f} m/s"
)

plt.xlabel("Tiempo [s]")
plt.ylabel("Velocidad [m/s]")
plt.grid()
plt.legend()
plt.show()

