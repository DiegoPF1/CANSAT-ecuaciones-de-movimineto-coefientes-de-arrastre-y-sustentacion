import numpy as np
from .constantes import g, R
from .masa_molar_aire_humedo import masa_molar_aire_humedo
def coeficiente_sustentacion_aire_humedo(T, T_c,  p, A_a, m, m_s_p, m_a, v_t, v_t_s_p, v_t_a, h_r):
	M_ah = masa_molar_aire_humedo(T_c, p, h_r)
	R_ah = R/M_ah
	c_l_aire_humedo = ((2*R_ah*T*g)/(p*A_a))*((m/v_t**2)-((m_s_p/v_t_s_p**2)+ (m_a/v_t_a**2)))
	return c_l_aire_humedo

