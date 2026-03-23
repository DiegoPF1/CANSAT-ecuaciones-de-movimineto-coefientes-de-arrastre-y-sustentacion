import numpy as np 
from caida_libre_autogiro.ecuaciones_movimiento  import tiempo_caida, velocidad, posicion
t=2
v_t=16.4
x=posicion(t,v_t)
print (x)
