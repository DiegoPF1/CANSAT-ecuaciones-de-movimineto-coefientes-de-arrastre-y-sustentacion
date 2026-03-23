import numpy as np
from .constantes import g
def velocidad(t, v_t):
        return (v_t*np.tanh(g*t/v_t))
def posicion(t, v_t):
        return ((v_t**2/g)*np.log(np.cosh(g*t/v_t))) 
def tiempo_caida(x, v_t):
        return ((v_t/g)*np.arccosh(np.exp(x*g/(v_t**2))))


