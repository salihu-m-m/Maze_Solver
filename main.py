from tkinter import Tk, BOTH, Canvas
from cell import cell
from graphics import Window
from maze import Maze    
def main():
    win = Window(800, 600)
    num_rows = 10
    num_cols = 10
    margin = 50
    screen_x = 800
    screen_y = 600
    cell_size_x = (screen_x - 2 * margin) / num_cols
    cell_size_y = (screen_y - 2 * margin) / num_rows

    maze = Maze(margin, margin, num_rows, num_cols, cell_size_x, cell_size_y, win, seed=10)
    maze.solve()

        



    
    win.wait_for_close()



if __name__ ==  "__main__":
    main()

        
