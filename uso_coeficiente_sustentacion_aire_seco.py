from caida_libre_autogiro.coeficiente_sustentacion_aire_seco import coeficiente_sustentacion_aire_seco
T_c = float(input("Ingrese el valor de la temperatura [°c]:"))
p = float(input("ingrese el valor de la presion [Pa]:"))
A_a = float(input("Area total de las alas [m^{2}]:"))
m = float(input("Ingrese el valor de la masa [kg] del sistema completo (sistema principal + sistema de autogiro):"))
m_s_p = float(input("Ingrese el valor de la masa [kg] del sistema principal"))
m_a = float(input("Ingrese el valor de la masa [kg] de las helices:"))
v_t = float(input("Ingrese el valor de la velocidad terminal [m/s] del sistema completo (sistema principal + sistema de autogiro"))
v_t_s_p = float(input("Ingrese el valor de la velocidad terminal [m/s] del sistema principal"))
v_t_a = float(input("Ingrese el valor de la velocidad terminal [m/s] de las helices:"))
T = T_c + 273.5
c_sustentacion_aire_seco = coeficiente_sustentacion_aire_seco(T, p, A_a, m, m_s_p, m_a, v_t, v_t_s_p, v_t_a)
print ("El coeficiente de sutentacion en aire seco es:", c_sustentacion_aire_seco)
