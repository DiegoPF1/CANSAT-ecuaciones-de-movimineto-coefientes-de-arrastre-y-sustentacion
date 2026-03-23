import numpy as np
from .constantes import g, R
from .masa_molar_aire_humedo import masa_molar_aire_humedo
def coeficiente_arrastre_aire_humedo(T, T_c,  p, m, A, v_t, h_r):
	M_ah = masa_molar_aire_humedo(T_c, p, h_r)
	R_ah = R/M_ah
	c_d_aire_humedo = (2*R_ah*T*m*g)/(p*A*v_t**2)
	return c_d_aire_humedo

