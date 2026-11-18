# Planteo del problema: importar principal desde otro programa.
# principal.py y otro.py están en la misma carpeta.

# Carga principal.py y ejecuta sus instrucciones de nivel superior.
# En principal.py, __name__ vale "principal": su if no llama a iniciar().

import principal

# Aquí consultamos el __name__ de otro.py, no el del módulo importado.
# Como ejecutamos otro.py con Run, este valor es "__main__".
print("otro.py:", __name__)

# Al ejecutar este archivo, la salida es:
# principal.py: principal
# otro.py: __main__

# Cada módulo conserva su propio __name__, aunque se agreguen otros imports.
# La condición permite importar definiciones sin arrancar las tareas del programa.
# No evita ejecutar otras instrucciones de nivel superior, como el print anterior.
