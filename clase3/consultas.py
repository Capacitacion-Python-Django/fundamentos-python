"""Consultas y registro de turnos en una agenda en memoria."""

from turnos import TurnoPresencial, registrar_consulta


def buscar_por_estado(agenda, estado="pendiente"):
    resultado = []
    for t in agenda:
        if t.estado_actual() == estado:
            resultado.append(t.codigo)
    return resultado


@registrar_consulta
def codigos(*args):
    return [t.codigo for t in args]


def filtrar(agenda, **kwargs):
    # Los criterios desconocidos se ignoran; la lista original no se modifica.
    if "estado" in kwargs:
        estado = kwargs["estado"]
        agenda = [t for t in agenda if t.estado_actual() == estado]
    if "codigo" in kwargs:
        codigo = kwargs["codigo"]
        agenda = [t for t in agenda if t.codigo == codigo]
    return [t.codigo for t in agenda]


def registrar(agenda, *args, **kwargs):
    turno = TurnoPresencial(*args, **kwargs)
    agenda.append(turno)
    return turno


def obtener_codigo(turno):
    return turno.codigo


@registrar_consulta
def contar_turnos(agenda):
    return len(agenda)
