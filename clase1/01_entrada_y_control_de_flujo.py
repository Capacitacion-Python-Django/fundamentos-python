# Registrar una solicitud con cuotas
# Una persona solicita un importe y elige cómo devolverlo en cuotas iguales.
# Vamos a pedir sus datos, permitir corregir importes inválidos y limitar a tres
# los intentos para elegir entre 3, 6 o 12 cuotas. Con una elección válida,
# mostraremos el importe por cuota y si supera el máximo mensual declarado.

# Leer y corregir el importe
nombre_solicitante = input("Nombre: ")
monto_solicitado = int(input("Monto en pesos enteros: "))
while monto_solicitado <= 0:
    monto_solicitado = int(input("El monto debe ser positivo. Ingresalo otra vez: "))
maximo_mensual = int(input("Máximo que puede pagar por mes: "))
while maximo_mensual <= 0:
    maximo_mensual = int(input("Ingresá un máximo mensual positivo: "))

# Limitar los intentos
cuotas_elegidas = None
for intento in range(1, 4):
    opcion = input(f"Intento {intento}/3. Elegí 3, 6 o 12 cuotas: ")
    if opcion not in ("3", "6", "12"):
        print("Opción inválida.")
        continue
    cuotas_elegidas = int(opcion)
    break

# Calcular y decidir
if cuotas_elegidas is None:
    print("Solicitud sin plan de cuotas: se agotaron los intentos.")
else:
    importe_cuota = monto_solicitado / cuotas_elegidas
    if importe_cuota <= maximo_mensual:
        resultado = "Dentro del máximo mensual"
    else:
        resultado = "Supera el máximo mensual"
    print(f"{nombre_solicitante}: {cuotas_elegidas} cuotas de ${importe_cuota:.2f}")
    print(resultado)
