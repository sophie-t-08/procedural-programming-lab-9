class Rectangle:
   def __init__(self, length, width):
       self.length = length
       self.width = width

   def area(self):
       return self.length * self.width
   
   def perimeter(self):
       return 2 * (self.length + self.width)

   def display_info(self):
       print(f"Length: {self.length}, Width: {self.width}, Perimeter: {self.perimeter()}, Area: {self.area()}")

my_rectangle = Rectangle(5, 3)
my_rectangle.display_info()