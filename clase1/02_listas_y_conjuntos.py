# Organizar los turnos de atención
# En una oficina se atiende por orden de turno. Se cargó mal el nombre de Luis,
# Pedro pide un turno nuevo y Marta cancela. Ana y Pedro ya están en la sala.
# Vamos a actualizar la lista, consultar los próximos turnos y registrar
# que Ana fue atendida.

# Actualizar los turnos
turnos_pendientes = ["Ana", "Lusi", "Marta"]
turnos_pendientes[1] = "Luis"  # Corregimos un nombre mal cargado.
turnos_pendientes.append("Pedro")  # Pedro pide un turno.
turnos_pendientes.remove("Marta")  # Marta cancela.

print("Próximos dos turnos:", turnos_pendientes[:2])
print("Listado por nombre:", sorted(turnos_pendientes))

# Comprobar quién llegó
personas_presentes = {"Ana", "Pedro"}
personas_presentes.add("Ana")  # Registrar otra vez a Ana no la duplica.
print("Personas presentes:", len(personas_presentes))
print("¿Llegó el próximo turno?", turnos_pendientes[0] in personas_presentes)

# Atender el primer turno
persona_atendida = turnos_pendientes.pop(0)
personas_presentes.remove(persona_atendida)
print("Persona atendida:", persona_atendida)
print("Turnos pendientes:", turnos_pendientes)
