from .ecuaciones_movimiento import tiempo_caida, velocidad
def tiempo_velocidad_caida (x, v_t):
t = tiempo_caida(x, v_t)
v_caida = velocidad(t, v_t)
	return t, v_caida
