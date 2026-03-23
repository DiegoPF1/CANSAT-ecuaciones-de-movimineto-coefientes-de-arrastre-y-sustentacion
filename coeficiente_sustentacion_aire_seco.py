import numpy as np
from .constantes import g, R_as
def coeficiente_sustentacion_aire_seco(T, p, A_a, m, m_s_p, m_a, v_t, v_t_s_p, v_t_a):
	c_l_aire_seco = ((2*R_as*T*g)/(p*A_a))*((m/v_t**2)-((m_s_p/v_t_s_p**2)+(m_a/v_t_a**2)))
	return c_l_aire_seco
