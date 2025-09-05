'''
클래스 Car에서 다음 조건의 매직 메서드를 만들어 다음과 같은 결과가 나오도록 프로그램을 작성하시오
- __init__
- __str__
- __eq__:모든 속성이 같으면 True 반환

'''

class Car:
    def __init__(self,com,year,color):
        self.com = com
        self.year = year
        self.color = color
    
    def __str__(self):
        return f'자동차 회사: {self.com}, 연식: {self.year}, 색상: {self.color}'

    def __eq__(self,other):
        return True if self.com == other.com and self.year == other.year and self.color == other.color else False

myCar = Car('현대',2020,'검정')
yourCar = Car('기아',2021,'백색')
print(myCar)
print(yourCar)
print(myCar == yourCar)