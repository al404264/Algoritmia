import sys
from typing import *


# Entrada: El descriptor de fichero. Podemos leer una línea de texto con f.readline().
#          El formato de la entrada se especifica en el apartado 2.1.
# Salida: Una lista de booleanos con True si la moneda está cara arriba (‘o’) o
#         False si está cara abajo (‘x’).
def read_data(f) -> List[bool]:
    raise NotImplementedError()


# Entrada: Un parámetro, el mismo que devuelve la función read_data.
# Salida: Lista de enteros con las instrucciones para el robot.
def process(stack: List[bool]) -> List[int]:
    sol=[]
    arriba=True
    lista= stack                    #oxooxoxx
    if False in lista:
        lista.reverse()
        it=len(lista)-1- lista.index(not arriba)
        lista=stack[:it]                            #Si los terminos finales tienen 'o' no nos interesan y nos los quitamos de encima                                          #Número de la iteración
        while len(lista)>0:
            if lista[0]==arriba:                #Si el primer elemento es o en iteraciones pares o x en iteraciones impares
                primerelemdist=lista.index(not arriba)
                sol.append(primerelemdist)
                sol.append(len(lista))
                if len(lista) == primerelemdist+1 or arriba not in lista[primerelemdist+1:]:
                    return sol
                primerelemig= lista.index(arriba, primerelemdist+1)
                lista.reverse()
                lista=lista[:len(lista) - primerelemig-1]
            else:                               #En este else solo entra si la stack inicial empieza por x
                sol.append(len(lista))          #Hacemos un giro completo
                if arriba not in lista:
                    return sol                  #Si el stack son todas x, acaba con solo un giro completo
                primerelemdist=lista.index(arriba)      #Buscamos la primera cara
                lista.reverse()
                lista=lista[:len(lista) - primerelemdist-1] #Giramos y quitamos de la lista de trabajo los elementos que ya estan bien puestos
            arriba=not arriba                   #En vez de cambiar manualmente los valores, cambiamos el elemento buscado de True a False o de False a True para la siguiente iteracion
    return sol


# Entrada: Un parámetro, el mismo que devuelve la función process.
# Salida: No devuelve nada. Solo muestra líneas de texto por la salida estándar
#         siguiendo el formato que se detalla en el apartado 2.2.
def show_results(solution: List[int]):
    raise NotImplementedError()


if __name__ == '__main__':
    my_stack = read_data(sys.stdin)
    my_solution = process(my_stack)
    show_results(my_solution)
