import sys
from typing import *

infinity = float('infinity')

def read_data(f) -> List[int]:
    return [int(line) for line in f.readlines()]

def process(v: List[int]) -> Tuple[int, int, int]:
    def div_solve(start: int, end: int) -> Tuple[int, int, int]:
        ne = end - start
        if ne == 0:
            raise Exception("IMPOSSIBLE")
        elif ne == 1:
            return v[start], start, start + 1
        else:
            h = (start + end) // 2
            best_left = div_solve(start, h)
            best_right = div_solve(h, end)
            right = 0
            max_right = -infinity
            pos_right = 0
            left = 0
            max_left = -infinity
            pos_left = 0
            for i in range(h, end):
                if v[i]=='c':
                    right+=1
                elif v[i]=='o':
                    right-=1
                if right >0 and right > max_right or right<0 and -right > max_right:
                    max_right, pos_right = right, i
            for j in range(h - 1, start - 1, -1):
                if v[j]=='c':
                    left+=1
                elif v[j]=='o':
                    left-=1
                if left > 0 and left > max_left or left<0 and -left> max_left:
                    max_left, pos_left = left, j
            best_center = (max_left + max_right, pos_left, pos_right + 1)
            return max(best_left, best_right, best_center)

    return div_solve(0, len(v))


def show_results(sol: int, b: int, e: int):
    print(sol)
    print(b)
    print(e)

if __name__ == "__main__":
    v = read_data(sys.stdin)
    sol, b, e = process(v)
    show_results(sol, b, e)