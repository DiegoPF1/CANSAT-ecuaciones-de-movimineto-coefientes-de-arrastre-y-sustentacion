#se importan las herramientas necesarias del paquete
from caida_libre_autogiro.masa_molar_aire_humedo import masa_molar_aire_humedo
#se definen los paramentros requeridos por las herramientas
T_c = float(input("Ingrese el valor de la temperatura [°C]:"))
p = float(input("Ingrese el valor de la presion [Pa]: "))
h_r = float(input("Ingrese el valor de la humedad relariva:"))
#se emplea la herramienta del paquete
M_ah = masa_molar_aire_humedo(T_c, p, h_r)
print ("La masa molar [kg/mol] del aire humedo: ", M_ah)


