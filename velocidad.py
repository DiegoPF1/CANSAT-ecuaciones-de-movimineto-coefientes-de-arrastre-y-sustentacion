import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit

# ------------------ CARGA DE DATOS ------------------
datos = np.genfromtxt(
    "Cansat_sensores.txt",
    delimiter=",",
    dtype=float,
    invalid_raise=False
)

# eliminar filas con NaN
datos = datos[~np.isnan(datos).any(axis=1)]

# tiempo en segundos
t_s = datos[:, 0] / 1000
dt = np.diff(t_s)
print("Δt medio =", np.mean(dt))

# posición (altura)
x = datos[:, 6]
mask = x > 2000
t_s = t_s[mask]
x = x[mask]

# ------------------ GRAFICA POSICIÓN ------------------
plt.plot(t_s, x, label="x(t)")
plt.xlabel("Tiempo [s]")
plt.ylabel("Altura [m]")
plt.grid()
plt.legend()
plt.show()

mask = (t_s > 8) & (t_s < 30)
t_c = t_s[mask]
x_c = x[mask]

# ------------------ VELOCIDAD PROMEDIADA ------------------
N = 10  # tamaño de ventana (ajusta entre 5 y 20)

dx = x_c[N:] - x_c[:-N]
dt = t_c[N:] - t_c[:-N]

v = dx / dt
t_v = t_c[N:]  # tiempo asociado a la velocidad



# ------------------ VELOCIDAD TERMINAL ------------------
mask_vt = (t_v > 12) & (t_v < 20)

def modelo_lineal(t, a, b):
    return a*t + b
popt, pcov = curve_fit(
    modelo_lineal,
    t_v[mask_vt],
    v[mask_vt]
)

a, b = popt



#v_terminal = np.mean(v[mask_vt])

#print(f"Velocidad terminal ≈ {v_terminal:.3f} m/s")

# recta ajustada
t_fit = np.linspace(t_v[mask_vt].min(), t_v[mask_vt].max(), 200)
v_fit = modelo_lineal(t_fit, a, b)

# ------------------ GRAFICA VELOCIDAD ------------------
plt.plot(t_v, v, '.', label="v(t) datos")
plt.plot(
    t_fit, v_fit, 'r-',
    label=f"Ajuste lineal: v = ({a:.2e}) t + {b:.2f}"
)

plt.xlabel("Tiempo [s]")
plt.ylabel("Velocidad [m/s]")
plt.grid()
plt.legend()
plt.show()

