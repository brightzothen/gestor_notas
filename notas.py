# Práctica 1 de uso de Git: Gestor de Notas.
# Programa que muestra una lista de alumnos con sus notas.

alumnos = [ { 'nombre' : 'Luís', 'nota' : 8.0 },
            { 'nombre' : 'Carlos', 'nota' : 6.5 },
            { 'nombre' : 'Ana', 'nota' : 7.0 },
            { 'nombre' : 'Lucía', 'nota' : 9.0 }
           ]

def main ():

    for alumno in alumnos:
        print(f'{alumno['nombre']} ha obtenido una nota de: {alumno['nota']}.')

if __name__ == '__main__':

    main()