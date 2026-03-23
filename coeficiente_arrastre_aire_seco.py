import numpy as np
from .constantes import g, R_as
def coeficiente_arrastre_aire_seco(T, p, m, A, v_t):
	c_d_aire_seco = (2*R_as*T*m*g)/(p*A*v_t**2)
	return c_d_aire_seco
