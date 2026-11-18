# Planteo del problema: Organizar los turnos de atención
# Una oficina atiende por orden de turno. El nombre de Luis está mal cargado,
# Pedro solicita un turno y Marta cancela. Ana y Pedro ya están en la sala.
# Se deben actualizar los turnos, consultar quién llegó y registrar la atención
# de la primera persona sin alterar el orden de los turnos restantes.

# Crea una lista que conserva el orden de atención.
turnos_pendientes = ["Ana", "Lusi", "Marta"]
# Reemplaza el nombre en el índice 1; los índices comienzan en cero.
turnos_pendientes[1] = "Luis"
# Agrega el nuevo turno al final de la lista.
turnos_pendientes.append("Pedro")
# Elimina de la lista el turno identificado por ese nombre.
turnos_pendientes.remove("Marta")

# Obtiene con slicing los dos primeros turnos, sin modificar la lista.
print("Próximos dos turnos:", turnos_pendientes[:2])
# Muestra una lista ordenada por nombre sin alterar el orden de atención.
print("Listado por nombre:", sorted(turnos_pendientes))

# Crea un conjunto de nombres únicos para registrar la presencia.
personas_presentes = {"Ana", "Pedro"}
# Agrega el nombre al conjunto; si ya existe, no lo duplica.
personas_presentes.add("Ana")
print("Personas presentes:", len(personas_presentes))
# Comprueba si el nombre del primer turno pertenece al conjunto de presentes.
print("¿Llegó el próximo turno?", turnos_pendientes[0] in personas_presentes)

# Extrae el primer turno y devuelve su nombre.
persona_atendida = turnos_pendientes.pop(0)
# Quita de las personas presentes a quien ya fue atendido.
personas_presentes.remove(persona_atendida)
print("Persona atendida:", persona_atendida)
print("Turnos pendientes:", turnos_pendientes)
