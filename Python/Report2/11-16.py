from abc import ABC, abstractmethod

class Polygon(ABC):
    @abstractmethod
    def area(self):
        print('면적 구하기 메서드 구현')

class Rectangle(Polygon):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height
    
rec = Rectangle(2.4, 4.3)
print(f'사각형의 면적: {rec.area():.2f}')

