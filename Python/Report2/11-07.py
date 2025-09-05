class Shape:
    PI = 3.141592

    @classmethod
    def circlearea(cls, r):
        return cls.PI * r * r
    
    @staticmethod
    def circleperimeter(r):
        return 2 * Shape.PI * r
    
print(f'{Shape.circlearea(2.7):.2f}')
print(f'{Shape.circleperimeter(2.7):.2f}')

s = Shape()
print(f'{s.circlearea(4.3):.2f}')
print(f'{s.circleperimeter(4.3):.2f}') 