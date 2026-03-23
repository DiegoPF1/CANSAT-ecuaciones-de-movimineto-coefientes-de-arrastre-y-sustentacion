import numpy as np
#se importan los elementos necesarios del paquete
from caida_libre_autogiro.constantes import g
from caida_libre_autogiro.ecuaciones_movimiento  import tiempo_caida, velocidad
#se pide al usuario que ingrese una serie de datos
c_d = float(input("Ingrese el coeficiente de arrastre que ofrece el aire:"))
c_l = float(input("Ingrese el coeficiente de sutentacion:")) 
m = float(input("Ingrese la masa [kg] del objeto :"))
x_c = float(input("Ingrese una distancia [m] para estimar su tiempo de caida:"))
rho = float(input("Ingrese el valor de la densidad [kg/m^{3}] del aire: "))
A = float(input("Ingrese el area [m^{2}] de la superficie en contacto con el flojo de aire:"))
Aa = float(input("Ingresar el area [m^{2}] total de las alas: "))
#se define v_t en terminos de los datos ingresados
c = 1/(c_d*(A + Aa) + c_l*Aa)
v_t = np.sqrt((2*m*g/rho)*c)
x = x_c
#se emplean las funciones
t = tiempo_caida(x, v_t)
v = velocidad(t,v_t)
#se imprimen los resultados
print (t,"s",v,"m/s")
