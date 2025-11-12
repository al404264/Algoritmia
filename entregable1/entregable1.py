
import sys
from typing import *

from algoritmia.datastructures.digraphs import UndirectedGraph
from algoritmia.datastructures.queues import Fifo

Vertex = Tuple[int, int]
Edge = Tuple[Vertex, Vertex]
Path = List[Vertex]
Pair = Tuple[int, int]


# -----------------------------------------------------


# - Recibe un descriptor de fichero que contiene lineas de texto que
#   representan un laberinto.
# - Devuelve una tupla de dos elementos:
#   - El primero: una tupla con el tamaño del laberinto: (num_rows, num_cols)
#   - El segundo: el grafo del laberinto.
def read_data(f) -> Tuple[Pair, UndirectedGraph]:
    dd = {'n': (-1, 0), 's': (1, 0), 'e': (0, 1), 'w': (0, -1)}
    m = []
    for line in f.readlines():
        m.append(line.strip().split(','))
    rows = len(m)
    cols = len(m[0])
    e = [((r, c), (r + dd[d][0], c + dd[d][1])) for r in range(rows)
         for c in range(cols) for d in 'nsew' if d not in m[r][c]]
    return (rows, cols), UndirectedGraph(E=e)


# - Tiene dos parámetros,
#   - El primero: una tupla con el tamaño del laberinto (num_rows, num_cols)
#   - El segundo: el grafo del laberinto.
# - Devuelve una tupla con tres elementos. Por orden:
#    - Una tupla (row, col) con la posición donde colocar el tesoro.
#    - Una lista de vértices con el camino desde la entrada hasta el tesoro.
#    - Una lista de vértices con el camino desde el tesoro hasta la salida.
def process(size: Pair, lab: UndirectedGraph) -> Tuple[Pair, Path, Path]:
    rows = size[0]
    cols = size[1]
    matrix = []
    for i in range(rows):
        matrix.append([0] * cols)
    queue = Fifo()
    seen = set()
    long = 0
    queue.push(((0, 0), (0, 0), long))
    seen.add((0, 0))
    while len(queue) > 0:
        u, v, l = queue.pop()
        long = l + 1
        matrix[v[0]][v[1]] += long
        for suc in lab.succs(v):
            if suc not in seen:
                seen.add(suc)
                queue.push((v, suc, long))
    seen.clear()
    long = 0
    queue.push(((rows - 1, cols - 1), (rows - 1, cols - 1), long))
    seen.add((rows - 1, cols - 1))
    while len(queue) > 0:
        u, v, l = queue.pop()
        long = l + 1
        matrix[v[0]][v[1]] += long
        for suc in lab.succs(v):
            if suc not in seen:
                seen.add(suc)
                queue.push((v, suc, long))
    max_vertex = (0, 0)
    max_length = 0
    for i in range(rows):
        for j in range(cols):
            if matrix[i][j] > max_length:
                max_vertex = (i, j)
                max_length = matrix[i][j]
    path1 = recover_path(bf_search(lab, (0, 0), max_vertex), max_vertex)
    path2 = recover_path(bf_search(lab, max_vertex, (rows - 1, cols - 1)), (rows - 1, cols - 1))
    return max_vertex, path1, path2


# - Tiene tres parámetros:
#    - una tupla (row, col).
#    - lista de vértices desde la entrada hasta el tesoro
#    - lista de vértices desde el tesoro hasta la salida
# - Muestra cuatro líneas por la salida estándar. Por orden:
#    - Fila del tesoro
#    - Columna del tesoro
#    - Longitud del camino desde la entrada hasta el tesoro (nº de vertices menos 1)
#    - Longitud del camino desde el tesoro hasta la salida (nº de vertices menos 1)
def show_results(pos: Pair, c1: Path, c2: Path):
    print(pos[0])
    print(pos[1])
    print(len(c1) - 1)
    print(len(c2) - 1)


def bf_search(g: UndirectedGraph, source: Vertex, target: Vertex) -> List[Edge]:
    edges = []
    queue = Fifo()
    seen = set()
    queue.push((source, source))
    seen.add(source)
    while len(queue) > 0:
        u, v = queue.pop()
        edges.append((u, v))
        if v == target:
            return edges
        for suc in g.succs(v):
            if suc not in seen:
                seen.add(suc)
                queue.push((v, suc))
    return edges


def recover_path(edges: List[Edge], target: Vertex) -> Path:
    bp = {}
    for (u, v) in edges:
        bp[v] = u
    path = [target]
    v = target
    while v != bp[v]:
        v = bp[v]
        path.append(v)
    path.reverse()
    return path


# -----------------------------------------------------


if __name__ == '__main__':
    size, lab = read_data(sys.stdin)
    pos, path1, path2 = process(size, lab)
    show_results(pos, path1, path2)