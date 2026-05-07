from graphics import  Point, Line
class cell():
    def __init__(self, Window=None):
        self.has_left_wall = True
        self.has_right_wall = True
        self.has_top_wall = True
        self.has_bottom_wall = True
        self.__x1 = -1
        self.__x2 = -1
        self.__y1 = -1
        self.__y2 = -1
        self.__win = Window
        self.visited = False
    def draw(self, __x1, __y1, __x2, __y2):
        if self.__win is None:
            return
        self.__x1 = __x1
        self.__y1 = __y1
        self.__x2 = __x2
        self.__y2 = __y2
        if self.has_left_wall == True:
            self.__win.draw_line(Line(Point(self.__x1, self.__y1), Point(self.__x1, self.__y2)), "black")
        else:
            self.__win.draw_line(Line(Point(self.__x1, self.__y1), Point(self.__x1, self.__y2)), "white")
        if self.has_right_wall == True:
            self.__win.draw_line(Line(Point(self.__x2, self.__y1), Point(self.__x2, self.__y2)), "black")
        else:
            self.__win.draw_line(Line(Point(self.__x2, self.__y1), Point(self.__x2, self.__y2)), "white")
        if self.has_top_wall == True:
            self.__win.draw_line(Line(Point(self.__x1, self.__y1), Point(self.__x2, self.__y1)), "black")
        else:
            self.__win.draw_line(Line(Point(self.__x1, self.__y1), Point(self.__x2, self.__y1)), "white")
        if self.has_bottom_wall == True:
            self.__win.draw_line(Line(Point(self.__x1,self.__y2), Point(self.__x2, self.__y2)), "black")
        else:
            self.__win.draw_line(Line(Point(self.__x1,self.__y2), Point(self.__x2, self.__y2)), "white")   
    def draw_move(self, to_cell, undo=False):
        if self.__win is None:
            return
        if undo == False:
            self.__win.draw_line(Line(Point((self.__x1 + self.__x2) / 2, (self.__y1 + self.__y2) / 2), Point((to_cell.__x1 + to_cell.__x2) / 2, (to_cell.__y1 + to_cell.__y2) / 2)), "red")
        else:
            self.__win.draw_line(Line(Point((self.__x1 + self.__x2) / 2, (self.__y1 + self.__y2) / 2), Point((to_cell.__x1 + to_cell.__x2) / 2, (to_cell.__y1 + to_cell.__y2) / 2)), "gray")