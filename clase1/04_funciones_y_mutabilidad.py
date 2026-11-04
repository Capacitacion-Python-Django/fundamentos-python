# Calcular presupuestos con reglas reutilizables
# Una oficina prepara presupuestos para comprar materiales. Cada presupuesto
# contiene importes de productos y puede sumar un único envío. Queremos reutilizar
# el cálculo, aplicar un descuento opcional y evaluar si alcanza el presupuesto.
# Además, prepararemos una alternativa con otro producto conservando la original.

# Definir el cálculo
def calcular_total(importes, envio=0, descuento=0):
    """Aplica el descuento porcentual a los productos y suma el envío."""
    subtotal = sum(importes)
    return subtotal * (1 - descuento / 100) + envio


importes_originales = [8000, 15000]
print("Sin extras:", calcular_total(importes_originales))
total_con_envio = calcular_total(importes_originales, envio=1000)
print(f"Con envío: ${total_con_envio:.2f}")
total_con_descuento = calcular_total(
    importes_originales, descuento=10, envio=1000
)
print(f"Con descuento y envío: ${total_con_descuento:.2f}")
print("¿Alcanza con $22000?", total_con_descuento <= 22000)

# Preparar una alternativa
def agregar_producto(importes, nuevo_importe):
    """Devuelve otro presupuesto que incluye el nuevo producto."""
    alternativa = importes.copy()
    alternativa.append(nuevo_importe)
    return alternativa


importes_alternativos = agregar_producto(importes_originales, 5000)
print("Original:", importes_originales)
print("Alternativa:", importes_alternativos)
print("Total alternativo:", calcular_total(importes_alternativos, envio=1000))
