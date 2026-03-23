#se importan las herramientas necesarias del paquete
from caida_libre_autogiro.coeficiente_arrastre_aire_humedo import coeficiente_arrastre_aire_humedo
#se definen los parametros necesarios para las herramientas
T_c = float(input("ingresa el valor de la temperatura [°c]:"))
m = float(input("Ingrese la masa [kg] del objeto :"))
p = float(input("Ingrese el valor de la presion [Pa]: "))
A = float(input("Ingrese el area [m^{2}] de la superficie en contacto con el flujo de aire:"))
v_t = float(input("Ingresa el valor de la velocidad terminal [m/s]:"))
h_r = float(input("Ingrese el valor de la humedad relativa:"))
#la temperatura entra en °c pero la ecuacion debe recivirla en K
T = T_c + 273.5
#se emplea la herramienta del paquete
c_d_aire_humedo = coeficiente_arrastre_aire_humedo (T, T_c,  p, m, A, v_t, h_r)
print ("El coeficiente de arrastre en aire humedo es:", c_d_aire_humedo)
