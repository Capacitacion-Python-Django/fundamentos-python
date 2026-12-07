# Clase 3 · Gestión de turnos

Un programa de consola administra una agenda de turnos presenciales y virtuales.
Los datos se mantienen en memoria y los turnos se asocian con objetos `Solicitante`.

## Archivos

| Archivo | Contenido |
| --- | --- |
| `turnos.py` | Solicitante, Oficina, Turno, sus subclases y el decorador. |
| `consultas.py` | Búsquedas, filtros, registro y consultas de la agenda. |
| `main.py` | Creación de objetos y ejecución del caso completo. |

## Ejecución

Desde la raíz del proyecto:

```powershell
python clase3/main.py
```

No se necesitan paquetes externos. Importar los módulos no ejecuta el programa.

## Modelo y reglas

- `Solicitante` tiene código y nombre. Varios turnos pueden compartir el mismo
  objeto solicitante.
- `Turno` tiene código, solicitante, fecha/hora y estado privado.
- `TurnoPresencial` agrega sede y número de oficina.
- `TurnoVirtual` agrega plataforma y enlace.
- Cada turno empieza pendiente y puede confirmarse una sola vez. La duración
  debe ser un entero positivo: hasta 60 minutos para presencial y 30 para virtual.
  Los booleanos no son duraciones válidas.
- Los códigos de turno se validan en el constructor: deben ser enteros positivos.
  `Solicitante.codigo_valido()` permite consultar esa condición, pero el constructor
  de Solicitante no la aplica automáticamente.
- El estado se consulta con `estado_actual()` o la propiedad de solo lectura `estado`.
- `Oficina` muestra un nombre validado mediante getter, setter y propiedad. Es un
  objeto auxiliar; el atributo `oficina` de un turno presencial sigue siendo numérico.

Las consultas permiten buscar por estado, combinar filtros de estado y código,
obtener códigos, contar turnos y ordenar por código, fecha o nombre del solicitante.
`registrar()` agrega un presencial y devuelve el objeto creado. El decorador
`registrar_consulta` imprime un mensaje y conserva el resultado de la función.
`mostrar(*avisos, **opciones)` imprime instrucciones y avisos con un canal opcional.

## Tres tipos de método

| Llamada | Recibe automáticamente | Función |
| --- | --- | --- |
| `p.confirmar(40)` | La instancia `self` | Valida y cambia el estado de ese turno. |
| `Solicitante.objeto_desde_datos(datos)` | La clase `cls` | Crea un solicitante a partir de un diccionario. |
| `Solicitante.codigo_valido(3)` | Ninguna instancia ni clase | Comprueba el código recibido. |

Como extensión, `Turno.desde_datos()` se hereda: llamado desde `TurnoVirtual`
crea un virtual y desde `TurnoPresencial` crea un presencial. El diccionario debe
incluir todos los parámetros del constructor de la modalidad, incluido un objeto
Solicitante.

## Recorrido del programa

- Ana se crea con el método de clase y se consulta la validez de su código.
- Se crean un presencial y un virtual con todos sus datos.
- Al confirmar con 40 minutos, el presencial queda confirmado y el virtual
  permanece pendiente porque excede su límite.
- Se registra el presencial 103, que comparte el objeto Ana con el turno 101.
- Los pendientes son `[102, 103]`; el filtro de confirmado y código 101 devuelve
  `[101]`. La agenda contiene tres turnos.
- El orden por horario descendente es `[103, 102, 101]`.
- El presencial muestra sus instrucciones y dos avisos.

Los comentarios de `main.py` describen el propósito de cada bloque. Las clases
conservan getter, setter, propiedades y fábricas aunque el programa no invoque
cada alternativa. `obtener_codigo()` permite usar una función nombrada como
criterio de ordenamiento, además de lambda.

Las fechas son texto `AAAA-MM-DD HH:MM`; no se valida su formato, los horarios
ocupados ni la unicidad de los códigos. No hay persistencia. Los enlaces son
ficticios y `canal` es una etiqueta impresa, no un envío a un servicio externo.
