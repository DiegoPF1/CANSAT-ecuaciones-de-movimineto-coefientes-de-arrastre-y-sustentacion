import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit
from caida_libre_autogiro.constantes import g, R_as

# ------------------ CARGA DE DATOS ------------------
datos = np.genfromtxt(
    "Cansat_sensores.txt",
    delimiter=",",
    dtype=float,
    invalid_raise=False
)

# eliminar filas con NaN
datos = datos[~np.isnan(datos).any(axis=1)]
#----------------- Extraccion de datos----------------
T = datos[:,5]
p = datos[:,4]
t_s = datos[:,0] / 1000
T_k = T + 273.15
p_0 = p[0]

#----------------calculo de altura barometrica-----------
h=((R_as*T_k)/g)*np.log(p_0/p)
#--------------graficamos la posicion con el tiempo--------------
plt.plot(t_s, h, label="altura barometrica")
plt.xlabel("Tiempo [s]")
plt.ylabel("altura barometrica [m]")
plt.grid()
plt.legend()
plt.show()


mask = (t_s > 8) & (t_s < 30)
t_c = t_s[mask]
h_c = h[mask]

# ------------------ VELOCIDAD PROMEDIADA ------------------
N = 10  # tamaño de ventana (ajusta entre 5 y 20)

dh = h_c[N:] - h_c[:-N]
dt = t_c[N:] - t_c[:-N]

v = dh / dt
t_v = t_c[N:]  # tiempo asociado a la velocidad



# ------------------ VELOCIDAD TERMINAL ------------------
mask_vt = (t_v > 20) & (t_v < 30)

# -------- MODELO CONSTANTE --------
def modelo_constante(t, v_t):
    return v_t * np.ones_like(t)

# Ajuste
popt, pcov = curve_fit(
    modelo_constante,
    t_v[mask_vt],
    v[mask_vt]
)

v_terminal = popt[0]

# Curva ajustada
t_fit = np.linspace(t_v[mask_vt].min(), t_v[mask_vt].max(), 200)
v_fit = modelo_constante(t_fit, v_terminal)

# ------------------ GRAFICA VELOCIDAD ------------------
plt.plot(t_v, v, '.', label="v(t) datos")
plt.plot(
    t_fit, v_fit, 'r--',
    label=f"Ajuste constante: vₜ = {v_terminal:.2f} m/s"
)

plt.xlabel("Tiempo [s]")
plt.ylabel("Velocidad [m/s]")
plt.grid()
plt.legend()
plt.show()

