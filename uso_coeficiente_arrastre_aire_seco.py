#se importa la herramienta necesaria del paquete
from caida_libre_autogiro.coeficiente_arrastre_aire_seco import coeficiente_arrastre_aire_seco
#se pide al usuario que ingrese los paramentros necesarios
T_c = float(input("ingresa el valor de la temperatura [°c]:"))
m = float(input("Ingrese la masa [kg] del objeto :"))
p = float(input("Ingrese el valor de la presion [Pa] "))
A = float(input("Ingrese el area [m^{2}] de la superficie en contacto con el flujo de aire:"))
v_t = float(input("Ingresa el valor de la velocidad terminal [m/s]:"))
#la temperatura entra en °c pero la ecuacion debe recivirla en K
T = T_c + 273.5
#se emplea la herramienta del paquete
c_d_aire_seco = coeficiente_arrastre_aire_seco (T, p, m, A, v_t)
print ("El coeficiente de arrastre del aire esta dado por:", c_d_aire_seco)
