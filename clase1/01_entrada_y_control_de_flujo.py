# Planteo del problema: Registrar una solicitud con cuotas
# Una persona solicita un importe y elige devolverlo en 3, 6 o 12 cuotas iguales.
# El programa debe pedir importes positivos, permitir tres intentos para elegir
# el plan y comprobar si la cuota supera el máximo mensual de la persona.
# Los importes se ingresan como números enteros; el cálculo no incluye intereses.

# Lee el nombre como una cadena de texto.
nombre_solicitante = input("Nombre: ")
# Lee el importe y convierte la entrada de texto a un entero.
monto_solicitado = int(input("Monto en pesos enteros: "))
# Repite la lectura mientras el importe no sea positivo.
while monto_solicitado <= 0:
    # Reemplaza el importe anterior por una nueva entrada convertida a entero.
    monto_solicitado = int(input("El monto debe ser positivo. Ingresalo otra vez: "))
# Obtiene como entero el límite mensual declarado por la persona.
maximo_mensual = int(input("Máximo que puede pagar por mes: "))
# Solicita otra entrada mientras el máximo mensual sea inválido.
while maximo_mensual <= 0:
    # Actualiza el máximo mensual con el nuevo valor ingresado.
    maximo_mensual = int(input("Ingresá un máximo mensual positivo: "))

# Representa que todavía no se eligió un plan válido.
cuotas_elegidas = None
# Genera los intentos 1, 2 y 3; el límite final de range no se incluye.
for intento in range(1, 4):
    # Lee la opción como texto y muestra el número de intento actual.
    opcion = input(f"Intento {intento}/3. Elegí 3, 6 o 12 cuotas: ")
    # Comprueba si la entrada está fuera de los planes permitidos.
    if opcion not in ("3", "6", "12"):
        print("Opción inválida.")
        # Salta al siguiente intento sin ejecutar las instrucciones restantes del bucle.
        continue
    # Convierte a entero una opción que ya se comprobó válida.
    cuotas_elegidas = int(opcion)
    # Termina el bucle al encontrar un plan válido.
    break

# Comprueba si se agotaron los intentos sin elegir un plan.
if cuotas_elegidas is None:
    print("Solicitud sin plan de cuotas: se agotaron los intentos.")
else:
    # Divide el importe en cuotas iguales, sin intereses.
    importe_cuota = monto_solicitado / cuotas_elegidas
    # Compara la cuota calculada con el máximo mensual declarado.
    if importe_cuota <= maximo_mensual:
        # Guarda el mensaje correspondiente a una cuota que puede cubrirse.
        resultado = "Dentro del máximo mensual"
    else:
        # Guarda el mensaje correspondiente a una cuota superior al máximo.
        resultado = "Supera el máximo mensual"
    # Inserta los valores en el mensaje y muestra el importe con dos decimales.
    print(f"{nombre_solicitante}: {cuotas_elegidas} cuotas de ${importe_cuota:.2f}")
    print(resultado)
