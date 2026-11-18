# Planteo del problema: reutilizar una función sin iniciar el programa al importar.
# Este archivo tiene su propia variable global __name__, asignada por Python.

def iniciar():
    # Este mensaje solo aparece cuando se llama a la función.
    print("Sistema de solicitudes")


# Esta instrucción está fuera de la función: también se ejecuta al importar.
print("principal.py:", __name__)

# Si ejecutamos principal.py, su __name__ vale "__main__" y se llama a iniciar.
# Si lo importamos, su __name__ vale "principal" y esta llamada no se ejecuta.
if __name__ == "__main__":
    iniciar()

# Al ejecutar este archivo con Run, la salida es:
# principal.py: __main__
# Sistema de solicitudes
