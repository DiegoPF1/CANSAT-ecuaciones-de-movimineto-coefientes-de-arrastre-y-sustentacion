from scipy.optimize import curve_fit
def modelo_constante (t,c):
	return c
def ajuste (t,v):
	t_max = t.max()
	mask = t > 0.7*t_max
	c_ajuste, cov = curve_fit(modelo_constante, t[mask], v[mask])
	v_terminal = c_ajuste[0]
	return v_terminal, cov
