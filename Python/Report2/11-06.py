class Degree:
    @staticmethod
    def tofahrenheit(celsius):
        return celsius * 1.8 + 32
    
    @staticmethod
    def tocelsius(fahrenheit):
        return (fahrenheit - 32) / 1.8
    
print(f'{Degree.tofahrenheit(30):.2f}')
print(f'{Degree.tocelsius(100):.2f}')

d=Degree()
print(f'{d.tofahrenheit(35):.2f}')
print(f'{d.tocelsius(90):.2f}')
