from abc import ABC , abstractmethod
class Shape(ABC):
    def __init__(self,color):
        self.color = color
    @abstractmethod
    def get_shape(self):
        pass
        
    def get_color(self):
        self.color.get_color()
        
class Color(ABC):
    def get_color(self):
        pass
    
class Square(Shape):
    def get_shape(self):
        print("the shape is square")
        
class Circla(Shape):
    def get_shape(self):
        print("the shape is circla")
        
class Red(Color):
    def get_color(self):
        print("the color is red")
class Blue(Color):
    def get_color(self):
        print("the color is blue")
        
color_blue = Blue()
coloer_red = Red()
red_square = Square(coloer_red)
blue_circla = Circla(color_blue)

coloer_red.get_color()
red_square.get_shape()
blue_circla.get_shape()
blue_circla.get_color()

