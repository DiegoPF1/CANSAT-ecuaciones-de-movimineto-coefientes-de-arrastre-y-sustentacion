#importamos las dependencias y las herramietas necesarias del paquete
import numpy as np
import matplotlib.pyplot as  plt
from  caida_libre_autogiro.constantes import g
from caida_libre_autogiro.ecuaciones_movimiento import velocidad
from caida_libre_autogiro.ajuste import  ajuste
#se pide al usuario que ingrese los datos necesarios
c_d = float(input("Ingrese el coeficiente de arrastre que ofrece el aire:"))
c_l = float(input("Ingrese el coeficiente de sutentacion:")) 
m = float(input("Ingrese la masa [kg] del objeto :"))
rho = float(input("Ingrese el valor de la densidad [kg/m^{3}] del aire: "))
A = float(input("Ingrese el area [m^{2}] de la superficie en contacto con el flujo de aire: " ))
Aa = float(input("Ingresar el area [m^{2}] total de las alas: "))
#se define la velocidad terminal(sitema de autogiro acivado y desactivado)
c = 1/(c_d*(A + Aa) + c_l*Aa) 
v_t_teorica = np.sqrt((2*m*g/rho)*c)
#se cerea un intervalo en el tiempo para graficar y ajustar
t_max = 200
t = np.linspace(0,t_max,200)
#se emplean las herramientas del paquete
v = velocidad (t,v_t_teorica)
v_t_ajustada, cov = ajuste(t,v)
#se grafican los resultados  
plt.plot(t, v, label="v(t)")
plt.hlines(v_t_ajustada, t.min(), t.max(),
           linestyles="--", color = "red", linewidth =2, label=f"v_t = {v_t_ajustada:.2f} m/s")

plt.xlabel("Tiempo")
plt.ylabel("Velocidad")
plt.legend()
plt.grid()
plt.show()

