class Rectangle:
    count = 0

    def __init__(self, width, height):
        self.width = width
        self.height = height
        Rectangle.count += 1

    def __str__(self):
        return f"사각형 가로: {self.width}, 세로: {self.height}"
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)
    
r1 = Rectangle(2.3, 3.2)
print(r1, f'면적: {r1.area():.2f}, 둘레: {r1.perimeter():.2f}')
print(Rectangle.count, r1.count)

r2 = Rectangle(1.4, 2.8)
print(r2, f'면적: {r2.area():.2f}, 둘레: {r2.perimeter():.2f}')
print(Rectangle.count, r1.count, r2.count)