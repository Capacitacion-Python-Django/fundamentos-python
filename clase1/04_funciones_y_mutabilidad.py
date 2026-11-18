# Planteo del problema: Calcular presupuestos con reglas reutilizables
# Una oficina necesita calcular presupuestos de materiales con envío y descuento
# opcionales. Debe comprobar si alcanza el dinero disponible y preparar otra
# alternativa que agregue un producto sin modificar la lista de importes original.

# Define un cálculo con envío y descuento opcionales, ambos con valor inicial 0.
def calcular_total(importes, envio=0, descuento=0):
    """Aplica el descuento porcentual a los productos y suma el envío."""
    # Suma los importes de los productos recibidos.
    subtotal = sum(importes)
    # Aplica el descuento a los productos, suma el envío y devuelve el total.
    return subtotal * (1 - descuento / 100) + envio


# Crea el presupuesto original como una lista de importes.
importes_originales = [8000, 15000]
print("Sin extras:", calcular_total(importes_originales))
# Indica el envío por nombre y conserva el descuento predeterminado.
total_con_envio = calcular_total(importes_originales, envio=1000)
print(f"Con envío: ${total_con_envio:.2f}")
# Pasa envío y descuento como argumentos nombrados para calcular el presupuesto.
total_con_descuento = calcular_total(
    importes_originales, descuento=10, envio=1000
)
print(f"Con descuento y envío: ${total_con_descuento:.2f}")
# Evalúa si el presupuesto calculado puede cubrirse con el dinero disponible.
print("¿Alcanza con $22000?", total_con_descuento <= 22000)

# Define una función que prepara otra lista de importes sin modificar la recibida.
def agregar_producto(importes, nuevo_importe):
    """Devuelve otro presupuesto que incluye el nuevo producto."""
    # Crea una copia de la lista para mantener intacto el presupuesto original.
    alternativa = importes.copy()
    # Agrega el nuevo importe a la copia.
    alternativa.append(nuevo_importe)
    # Devuelve la lista alternativa al código que llamó a la función.
    return alternativa


# Guarda el nuevo presupuesto que incluye un producto adicional.
importes_alternativos = agregar_producto(importes_originales, 5000)
print("Original:", importes_originales)
print("Alternativa:", importes_alternativos)
print("Total alternativo:", calcular_total(importes_alternativos, envio=1000))
