# Práctica 1 de uso de Git: Gestor de Notas.
# Programa que muestra una lista de alumnos con sus notas.

alumnos = [ { 'nombre' : 'Luís', 'nota' : 8.0 },
            { 'nombre' : 'Carlos', 'nota' : 6.5 },
            { 'nombre' : 'Ana', 'nota' : 7.0 },
            { 'nombre' : 'Lucía', 'nota' : 9.0 }
           ]

def nota_media ( lista_alumnos ):
    # Función que toma como parámetro una lista de diccionarios { alumno, nota }, y calcula la nota media.
    # Retorna el valor de la nota media o un mensaje de error si la lista estaba vacía.
    if not lista_alumnos:
        return print('Error: lista vacía')
    else:
        media = 0
        for alumno in lista_alumnos:
            media += alumno['nota']
        media = media / len(lista_alumnos)
        return media

def main ():

    for alumno in alumnos:
        print(f'{alumno['nombre']} ha obtenido una nota de: {alumno['nota']}.')
    print(f'\nLa nota media de la clase es de: {nota_media(alumnos):.2f}.')

if __name__ == '__main__':

    main()