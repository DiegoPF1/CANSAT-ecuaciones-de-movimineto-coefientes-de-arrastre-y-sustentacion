import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit
#------------------carga de datos-----------
datos = np.genfromtxt(
    "Cansat_sensores.txt",
    delimiter=",",
    dtype=float,
    invalid_raise=False
)

# eliminar filas con NaN
datos = datos[~np.isnan(datos).any(axis=1)]
