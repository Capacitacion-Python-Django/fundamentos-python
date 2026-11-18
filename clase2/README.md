# Clase 2 · Clases, objetos y organización del código

Material de consulta con problemas resueltos. Los importes se expresan en pesos enteros y las reglas de aprobación son didácticas.

| Ejercicio | Problema y conceptos                                                                                                |
| --- |---------------------------------------------------------------------------------------------------------------------|
| `01_clases_y_objetos.py` | Registrar solicitudes con datos independientes: clases, instancias y atributos.                                     |
| `02_metodos_y_estado.py` | Aprobar una solicitud una sola vez: métodos, retorno y estado.                                                      |
| `03_colecciones_y_referencias.py` | Preparar un lote de pendientes con importes mayores a $300000: listas de objetos, filtrado y totalización. |
| `04_relaciones_entre_objetos.py` | Compartir los datos de un titular entre solicitudes: relaciones y referencias.                                      |
| `05_validaciones_y_excepciones.py` | Rechazar importes inválidos conservando los datos: conversión, try, except y raise.                                 |
| `06_gestor_solicitudes/` | Organizar un gestor en módulos: clase, consultas y programa principal.                                              |

## Ejecución

Desde la raíz del proyecto:

```powershell
python clase2/01_clases_y_objetos.py
python clase2/02_metodos_y_estado.py
python clase2/03_colecciones_y_referencias.py
python clase2/04_relaciones_entre_objetos.py
python clase2/05_validaciones_y_excepciones.py
python clase2/06_gestor_solicitudes/main.py
```

No se necesitan paquetes externos. Los ejercicios 01–05 son independientes y cada uno define su propia clase. En el ejercicio 04, el titular es un objeto; en los demás es una cadena de texto.

En el ejercicio 06, `solicitud.py` contiene la clase y sus reglas, `reportes.py` contiene las consultas y `main.py` coordina la ejecución. Para ejecutar ese ejercicio se inicia `main.py`. Importar sus módulos no ejecuta el programa principal.

## Resultados de referencia

- Ejercicio 01: el importe de la primera solicitud cambia a 400000 y el de la segunda conserva 210000.
- Ejercicio 02: la primera aprobación devuelve True y la segunda False.
- Ejercicio 03: se seleccionan los códigos 101 y 104; son 2 solicitudes con total 650000.
- Ejercicio 04: las dos solicitudes consultan el mismo correo actualizado.
- Ejercicio 05: los valores inválidos conservan el importe anterior y la entrada válida lo actualiza a 400000.
- Ejercicio 06: quedan pendientes los códigos 101 y 103, con total 430000.
