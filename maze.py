import time
import random
from cell import cell
import sys
sys.setrecursionlimit(10000)


class Maze:
    def __init__(
            self,
            x1,
            y1,
            num_rows,
            num_cols,
            cell_size_x,
            cell_size_y,
            win= None,
            seed = None
        ):
        self.__x1 = x1
        self.__y1 = y1        
        self.__num_rows = num_rows
        self.__num_cols = num_cols
        self.__cell_size_x = cell_size_x
        self.__cell_size_y = cell_size_y
        self.__win = win
        self.__cells =[]
        self.__visited = False
        if seed is not None:
            random.seed(seed)
        self.__create_cells()
        self.__break_entrance_and_exit()
        self.__break_walls_r(0, 0)
        self.__reset_cells_visited()
    def __create_cells(self):
        for i in range(self.__num_cols):
            cols = []
            for j in range(self.__num_rows):
                c = cell(self.__win) 
                cols.append(c)  
            self.__cells.append(cols)
        for i in range(self.__num_cols):
            for j in range(self.__num_rows):
                self.__draw(i, j)
    def __draw(self, i, j):
        if self.__win is None:
                return
        x1 = self.__x1 + i * self.__cell_size_x
        y1 = self.__y1 + j * self.__cell_size_y
        x2 = x1 + self.__cell_size_x
        y2 = y1 + self.__cell_size_y
        self.__cells[i][j].draw(x1, y1, x2, y2)
        self.__animate()
    def __animate(self):
        if self.__win is None:
            return
        self.__win.redraw()
        time.sleep(0.05)
    def __break_entrance_and_exit(self):
        if self.__num_cols == 0 or self.__num_rows == 0:
            return
        self.__cells[0][0].has_left_wall = False
        self.__cells[self.__num_cols - 1][self.__num_rows - 1].has_right_wall = False
        self.__draw(0, 0)
        self.__draw(self.__num_cols - 1, self.__num_rows - 1)
    def __break_walls_r(self, i, j):
        if not self.__cells:
            return
        self.__cells[i][j].visited = True
        next_index_list = []
        while True:
            next_index_list = []
            if i > 0 and not self.__cells[i-1][j].visited:
                next_index_list.append((i-1, j))
            if i + 1 < self.__num_cols and not self.__cells[i+1][j].visited:
                next_index_list.append((i+1, j))
            if j-1 >= 0 and not self.__cells[i][j-1].visited:
                next_index_list.append((i, j-1))
            if j +1 < self.__num_rows and not self.__cells[i][j+1].visited:
                next_index_list.append((i, j+1))
            if len(next_index_list) == 0:
                self.__draw(i, j)
                return
            next_index = random.choice(next_index_list)
            next_i, next_j = next_index
            if next_i == i - 1:
                self.__cells[i][j].has_left_wall = False
                self.__cells[next_i][next_j].has_right_wall = False
            elif next_i == i + 1:
                self.__cells[i][j].has_right_wall = False
                self.__cells[next_i][next_j].has_left_wall = False
            elif next_j == j - 1:
                self.__cells[i][j].has_top_wall = False
                self.__cells[next_i][next_j].has_bottom_wall = False
            elif next_j == j + 1:
                self.__cells[i][j].has_bottom_wall = False
                self.__cells[next_i][next_j].has_top_wall = False
            self.__draw(i, j)
            self.__draw(next_i, next_j)
            self.__break_walls_r(next_i, next_j)
    def __reset_cells_visited(self):
        for i in range(self.__num_cols):
            for j in range(self.__num_rows):
                self.__cells[i][j].visited = False
    def solve(self):
        if self.__num_cols == 0 or self.__num_rows == 0:
            return
        self.__solve_r(0,0)
    def __solve_r(self, i, j):
        self.__animate()
        self.__cells[i][j].visited = True
        if i == self.__num_cols - 1 and j == self.__num_rows - 1:
            return True
        if i > 0 and not self.__cells[i][j].has_left_wall and not self.__cells[i-1][j].visited:
            self.__cells[i][j].draw_move(self.__cells[i-1][j])
            if self.__solve_r(i-1, j):
                return True
            self.__cells[i][j].draw_move(self.__cells[i-1][j], undo=True)
        if i + 1 < self.__num_cols and not self.__cells[i][j].has_right_wall and not self.__cells[i+1][j].visited:
            self.__cells[i][j].draw_move(self.__cells[i+1][j])
            if self.__solve_r(i+1, j):
                return True
            self.__cells[i][j].draw_move(self.__cells[i+1][j], undo=True)
        if j-1 >= 0 and not self.__cells[i][j].has_top_wall and not self.__cells[i][j-1].visited:
            self.__cells[i][j].draw_move(self.__cells[i][j-1])
            if self.__solve_r(i, j-1):
                return True
            self.__cells[i][j].draw_move(self.__cells[i][j-1], undo=True)
        if j +1 < self.__num_rows and not self.__cells[i][j].has_bottom_wall and not self.__cells[i][j+1].visited:
            self.__cells[i][j].draw_move(self.__cells[i][j+1])
            if self.__solve_r(i, j+1):
                return True
            self.__cells[i][j].draw_move(self.__cells[i][j+1], undo=True)
        return False
        
            
