import sys
from typing import *
from dataclasses import dataclass

from bt_scheme import DecisionSequence, bt_vc_solve

# Tipos ----------------------------------------------------------------------

Board    = List[List[str]]  # Matriz como lista de listas, con un carácter por celda ['#', 'o', '.']
Pos      = Tuple[int, int]  # Posición en el tablero: (fila,col)
Step     = Tuple[Pos, Pos]  # Un movimiento del puzle
Solution = Tuple[Step,...]  # Tupla con los movimientos que resuelven el puzle


# Funciones principales ------------------------------------------------------

# Salida. Matriz como lista de listas, con un carácter por celda ['#', 'o', '.']
def read_data(f) -> Board:
    board = []
    for line in f.readlines():
        board.append([e for e in line.strip()])
    return board

# Salida. La solución como una tupla de Step (o None, si no hay solución).
def process(board: Board) -> Optional[Solution]:
    @dataclass
    class Extra:
        board: Tuple[Tuple[str],...]
        free: Tuple[Pos,...]

    class SolitaireDS(DecisionSequence):
        def is_solution(self) -> bool:
            return len(self) == count - 1
        def successors(self) -> Iterable["SolitaireDS"]:
            n = len(self)
            if n < count - 1:
                for pos in self.extra.free:
                    top = pos[0] - 2
                    bot = pos[0] + 2
                    left = pos[1] - 2
                    right = pos[1] + 2
                    if top >= 0 and self.extra.board[top][pos[1]] == "o" and self.extra.board[top + 1][pos[1]] == "o":
                        new_free = list(self.extra.free)
                        aux_board = [list(r) for r in self.extra.board]
                        new_free.append((top, pos[1]))
                        aux_board[top][pos[1]] = "."
                        new_free.append(((top + 1), pos[1]))
                        aux_board[top + 1][pos[1]] = "."
                        new_free.remove((pos[0], pos[1]))
                        aux_board[pos[0]][pos[1]] = "o"
                        new_board = (tuple(r) for r in aux_board)
                        yield self.add_decision(((top, pos[1]), pos), Extra(tuple(new_board), tuple(new_free)))
                    if bot < len(board) and self.extra.board[bot][pos[1]] == "o" and self.extra.board[bot - 1][pos[1]] == "o":
                        new_free = list(self.extra.free)
                        aux_board = [list(r) for r in self.extra.board]
                        new_free.append(((bot - 1), pos[1]))
                        aux_board[bot - 1][pos[1]] = "."
                        new_free.append((bot, pos[1]))
                        aux_board[bot][pos[1]] = "."
                        new_free.remove((pos[0], pos[1]))
                        aux_board[pos[0]][pos[1]] = "o"
                        new_board = (tuple(r) for r in aux_board)
                        yield self.add_decision(((bot, pos[1]), pos), Extra(tuple(new_board), tuple(new_free)))
                    if left >= 0 and self.extra.board[pos[0]][left] == "o" and self.extra.board[pos[0]][left + 1] == "o":
                        new_free = list(self.extra.free)
                        aux_board = [list(r) for r in self.extra.board]
                        new_free.append((pos[0], left))
                        aux_board[pos[0]][left] = "."
                        new_free.append((pos[0], left + 1))
                        aux_board[pos[0]][left + 1] = "."
                        new_free.remove((pos[0], pos[1]))
                        aux_board[pos[0]][pos[1]] = "o"
                        new_board = (tuple(r) for r in aux_board)
                        yield self.add_decision(((pos[0], left), pos), Extra(tuple(new_board), tuple(new_free)))
                    if right < len(board[0]) and self.extra.board[pos[0]][right] == "o" and self.extra.board[pos[0]][right - 1] == "o":
                        new_free = list(self.extra.free)
                        aux_board = [list(r) for r in self.extra.board]
                        new_free.append((pos[0], right - 1))
                        aux_board[pos[0]][right - 1] = "."
                        new_free.append((pos[0], right))
                        aux_board[pos[0]][right] = "."
                        new_free.remove((pos[0], pos[1]))
                        aux_board[pos[0]][pos[1]] = "o"
                        new_board = (tuple(r) for r in aux_board)
                        yield self.add_decision(((pos[0], right), pos), Extra(tuple(new_board), tuple(new_free)))

        def state(self):
            return len(self), self.extra.board

    count = 0
    free = []
    for i in range(len(board)):
        for j in range(len(board[0])):
            if board[i][j] == 'o':
                count += 1
            elif board[i][j] == '.':
                free.append((i, j))

    t_board = []
    for r in board:
        t_board.append(tuple(r))

    initial_ds = SolitaireDS(Extra(tuple(t_board), tuple(free)))
    sols = bt_vc_solve(initial_ds)
    try:
        return next(sols)
    except:
        return None


def show_results(solution: Optional[Solution]):
    if solution == None:
        print("THERE IS NO SOLUTION")
    else:
        for sol in solution:
            print("{} {} {} {}".format(sol[0][0], sol[0][1], sol[1][0], sol[1][1]))


# Programa principal ------------------------------------------------------

if __name__ == '__main__':
    board = read_data(sys.stdin)
    solution = process(board)
    show_results(solution)