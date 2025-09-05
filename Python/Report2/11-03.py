class Circle:
    '''원을 표현하는 클래스'''
    def __init__(self, radius = 1):
        self.radius = radius

    def __str__(self):
        return f"원 반지름: {self.radius}"
    
    def __eq__(self, other):
        return True if self.radius == other.radius else False
    
    def setradius(self, radius):
        self.radius = radius

    def getradius(self):
        return self.radius
    
    def area(self):
        return self.radius * self.radius * 3.14

    def perimeter(self):
        return 2 * self.radius * 3.14
    
c1 = Circle(10)
print(f'원 반지름: {c1.getradius():.2f}')
print(f'원 면적: {c1.area():.2f}')
print(f'원 둘레: {c1.perimeter():.2f}')
print(c1)

c2 = Circle()
c2.setradius(20)
c3 = Circle(10)
print(c1 == c2)
print(c1 == c3)