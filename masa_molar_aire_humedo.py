import numpy as np
from caida_libre_autogiro.constantes import M_as, M_vapor, alpha, beta, gamma
def masa_molar_aire_humedo(T_c, p, h_r):
	x_as = 1-((h_r/p)*alpha*np.exp((beta/(T_c+gamma)*T_c)))
	x_v = ((h_r/p)*alpha*np.exp((beta/(T_c+gamma)*T_c)))
	M_aire_humedo = x_as*M_as + x_v*M_vapor
	return M_aire_humedo
