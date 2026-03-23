import numpy as np
import matplotlib.pyplot as plt
from caida_libre_autogiro.ajuste import ajuste

# --------------------------------------------------
# CARGA DE DATOS
# --------------------------------------------------
datos = np.genfromtxt(
    "Cansat_sensores.txt",
    delimiter=",",
    dtype=float,
    invalid_raise=False
)

# eliminar filas con NaN
datos = datos[~np.isnan(datos).any(axis=1)]

# --------------------------------------------------
# VARIABLES
# --------------------------------------------------
t_s = datos[:, 0] / 1000      # tiempo [s]
x   = datos[:, 6]             # altura [m]
p   = datos[:, 4]             # presión
T   = datos[:, 5]             # temperatura

# --------------------------------------------------
# LIMPIEZA: eliminar posiciones cero o inválidas
# --------------------------------------------------
mask = x > 0
t_s = t_s[mask]
x   = x[mask]
p   = p[mask]
T   = T[mask]
#-------------------------------------------------
#Temperatura contra posicion
#------------------------------------------------
plt.plot(x, T, label="Temperatura contra posicion")

plt.xlabel("Altura [m]")
plt.ylabel("Temperatura [°c]")
plt.legend()
plt.grid()
plt.show()

#-------------------------------------------------
#Presion  contra posicion
#------------------------------------------------

plt.plot(x, p, label="Presion contra posicion")

plt.xlabel("Altura [m]")
plt.ylabel("Presion [Pa]")
plt.legend()
plt.grid()
plt.show()

# --------------------------------------------------
# VELOCIDAD (derivada física)
# --------------------------------------------------

v = np.gradient(x, t_s)

# --------------------------------------------------
# AJUSTE DE VELOCIDAD TERMINAL
# (opcional: solo régimen final)
# --------------------------------------------------
mask_terminal = t_s > 0.7 * t_s.max()
v_terminal, cov = ajuste(t_s[mask_terminal], v[mask_terminal])
v_terminal = np.atleast_1d(v_terminal)[0]

# --------------------------------------------------
# GRAFICA COMBINADA: POSICIÓN + VELOCIDAD
# --------------------------------------------------
fig, ax1 = plt.subplots()

# eje izquierdo: posición
ax1.plot(t_s, x, color="tab:blue", label="Altura x(t)")
ax1.set_xlabel("Tiempo [s]")
ax1.set_ylabel("Altura [m]", color="tab:blue")
ax1.tick_params(axis="y", labelcolor="tab:blue")
ax1.grid()

# eje derecho: velocidad
ax2 = ax1.twinx()
ax2.plot(t_s, v, color="tab:red", label="Velocidad v(t)")
ax2.hlines(
    v_terminal,
    t_s.min(), t_s.max(),
    linestyles="--",
    linewidth=2,
    color="red",
    label=f"vₜ = {v_terminal:.2f} m/s"
)
ax2.set_ylabel("Velocidad [m/s]", color="tab:red")
ax2.tick_params(axis="y", labelcolor="tab:red")

# leyenda combinada
lines_1, labels_1 = ax1.get_legend_handles_labels()
lines_2, labels_2 = ax2.get_legend_handles_labels()
ax1.legend(lines_1 + lines_2, labels_1 + labels_2, loc="best")

fig.suptitle("Dinámica vertical del CanSat")
fig.tight_layout()
plt.show()

