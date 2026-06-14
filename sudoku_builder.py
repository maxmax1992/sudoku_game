import timeit
from typing import List

import numpy as np
from numpy.random import shuffle


class SudokuGrid:
    def __init__(self, grid=None):
        self.grid = [[0] * 9 for _ in range(9)] if grid is None else grid
        self.horiz_checker = {i: [0] * 10 for i in range(9)}
        self.vert_checker = {i: [0] * 10 for i in range(9)}
        self.inner_checker = {(x, y): [0] * 10 for x in range(3) for y in range(3)}

    def iter_inner_flat(self, x, y, is_iter=False):
        return [
            (i, j) for i in range(3 * x, 3 * (x + 1)) for j in range(3 * y, 3 * (y + 1))
        ]

    def iter_inner(self):
        for i in range(3):
            for j in range(3):
                yield (i, j)

    def can_place(self, num, flat_x, flat_y):
        return (
            self.grid[flat_x][flat_y] == 0
            and self.horiz_checker[flat_y][num] == 0
            and self.vert_checker[flat_x][num] == 0
            and self.inner_checker[(flat_x // 3, flat_y // 3)][num] == 0
        )

    def place(self, num, flat_x, flat_y):
        self.grid[flat_x][flat_y] = num
        self.horiz_checker[flat_y][num] = 1
        self.vert_checker[flat_x][num] = 1
        self.inner_checker[(flat_x // 3, flat_y // 3)][num] = 1

    def print_grid(self):
        print("----- Grid:")
        for i in range(9):
            print(self.grid[i])
        print("-----")

    def reset_grid(self):
        self.grid = [[0] * 9 for _ in range(9)]
        self.horiz_checker = {i: [0] * 10 for i in range(9)}
        self.vert_checker = {i: [0] * 10 for i in range(9)}
        self.inner_checker = {(x, y): [0] * 10 for x in range(3) for y in range(3)}

class SudokuBuilder:

    def __init__(self):
        self.grid = SudokuGrid()
    
    def build_sudoku(self) -> List[List[int]]:
        self.grid.reset_grid()
        valid_sudoku_found = False
        i = 0
        while not valid_sudoku_found:
            i += 1
            did_complete = True
            for num_to_place in range(1, 10):
                can_place_in_all_9 = True
                for inner_x, inner_y in self.grid.iter_inner():
                    num_placed_inner = False
                    arr = list(self.grid.iter_inner_flat(inner_x, inner_y))
                    shuffle(arr)
                    for (
                        flat_x,
                        flat_y,
                    ) in arr:
                        if self.grid.can_place(num_to_place, flat_x, flat_y):
                            self.grid.place(num_to_place, flat_x, flat_y)
                            num_placed_inner = True
                            break
                    if not num_placed_inner:
                        can_place_in_all_9 = False
                        break
                if not can_place_in_all_9:
                    self.grid.reset_grid()
                    did_complete = False
                    break
            if did_complete:
                valid_sudoku_found = True
        return self.grid.grid

if __name__ == "__main__":
    pass

