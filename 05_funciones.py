# 1. DEFINIMOS la función con la palabra clave 'def'
# Recibe como parámetro una temperatura y devuelve un mensaje de estado
def diagnosticar_temperatura (temp):
    if temp > 30.0:
        return "ALERTA: SOBRECALENTAMIENTO"
    elif temp < 18.0:
        return "ALERTA: TEMPERATURA MUY BAJA"
    else:
        return "ESTADO: NORMAL"

    #usamos o llamamos la funcion con diferentes datos

    #Ejemplo1: evaluamos con una sola lectura
sensor1 = 34.2
resultado = diagnosticar_temperatura(sensor1)
print(f"Sensor 1 ({sensor1} °C): {resultado}")

# Ejemplo B: Evaluando otra lectura en otra parte del código
sensor2 = 21.0

print(f"Sensor 2: ({sensor2}°C): {diagnosticar_temperatura(sensor2)}")


print("\n--- PROCESANDO LOTE DE SENSORES ---")
# Lista con varias lecturas registradas
mis_lecturas = [12.5, 25.0, 38.1, 19.4]

for lectura in mis_lecturas:
    estado = diagnosticar_temperatura(lectura)
    print(f"Lectura: {lectura}°C {estado}")