from tkinter import Tk, BOTH, Canvas
class Window():
    def __init__(self, width, height):
        self.__root = Tk()
        title = "Maze solver"
        self.__root.title(title)
        self.__canvas = Canvas(self.__root,width=width, height=height)
        self.__canvas.pack(fill=BOTH, expand=True)
        self.__running = False
        self.__root.protocol("WM_DELETE_WINDOW", self.close)

    def redraw(self):
        if self.__running == True:
            self.__root.update_idletasks()
            self.__root.update()
    def wait_for_close(self):
        self.__running = True
        while self.__running == True:
            self.redraw()
        print("Window closed")

    def draw_line(self, line, fill_color):
        line.draw(self.__canvas, fill_color)
    
    def close(self):
        self.__running = False
    
class Point():
    def __init__(self, x, y):
        self.x = x
        self.y = y
class Line():
    def __init__(self, p1, p2):
        self.p1 = p1
        self.p2 = p2
    
    def draw(self, canvas, fill_color):
        canvas.create_line(self.p1.x, self.p1.y, self.p2.x, self.p2.y, fill=fill_color, width=2 )
class cell():
    def __init__(self, Window):
        self.Window = Window
        self.has_left_wall = True
        self.has_right_wall = True
        self.has_top_wall = True
        self.has_bottom_wall = True
        self.__x1 = -1
        self.__x2 = -1
        self.__y1 = -1
        self.__y2 = -1
        self.__win = self.Window
    def draw(self, __x1, __y1, __x2, __y2):
        self.__x1 = __x1
        self.__y1 = __y1
        self.__x2 = __x2
        self.__y2 = __y2
        if self.has_left_wall == True:
            self.__win.draw_line(Line(Point(self.__x1, self.__y1), Point(self.__x1, self.__y2)), "black")
        if self.has_right_wall == True:
            self.__win.draw_line(Line(Point(self.__x2, self.__y1), Point(self.__x2, self.__y2)), "black")
        if self.has_top_wall == True:
            self.__win.draw_line(Line(Point(self.__x1, self.__y1), Point(self.__x2, self.__y1)), "black")
        if self.has_bottom_wall == True:    
            self.__win.draw_line(Line(Point(self.__x1, self.__y2), Point(self.__x2, self.__y2)), "black")    