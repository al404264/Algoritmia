import sys
from typing import *

Score = int                 # El tipo de las puntuaciones
Decision = int              # Un índice de globo
Decisions = List[Decision]  # Lista con los índices de los globos explotados

# ------------------------------------------------------------

# Salida: Una tupla con dos listas de enteros: (alturas de los globos, puntuaciones de los globos)
def read_data(f) -> Tuple[List[int], List[int]]:
    heights = []
    scores = []
    lines = f.readlines()
    for line in lines:
        l = line.split()
        heights.append(int(l[0]))
        scores.append(int(l[1]))
    return heights, scores


# Salida: Una tupla (puntuación, lista con los índices de los globos explotados)
def process(heights: List[int], scores: List[int]) -> Tuple[Score, Decisions]:
    def S(h: int, n: int) -> Score:
        if n == 0:
            return 0
        if (h, n) not in mem:
            if h < heights[n-1]:
                mem[h,n] = S(h, n-1)
            elif h == heights[n-1]:
                mem[h,n] = S(h, n-1) + scores[n-1]
            else:
                mem[h,n] = max(S(h, n-1), S(heights[n-1], n-1) + scores[n-1])

    mem: Dict[Tuple[int, int], Score] = {}
    return S(max(heights), len(heights)), [0, 0]


def show_results(score: int, decisions: List[int]):
    print(score)
    for d in decisions:
        print(d)

# ------------------------------------------------------------

if __name__ == '__main__':
    g_heights, g_scores = read_data(sys.stdin)
    g_score, g_decisions = process(g_heights, g_scores)
    show_results(g_score, g_decisions)