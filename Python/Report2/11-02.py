import datetime

class Singer:
    def __init__(self, name, debut):
        '''가수를 표현하는 클래스'''
        self.name = name
        self.debut = debut

    def introduce(self):
        print(f"안녕하세요! 가수 {self.name}입니다")
    
    def age(self):
        year = datetime.date.today().year
        print(f"데뷔한지 {(year - self.debut + 1)}년이 되었네요")

iyou = Singer("아이유", 2008)
iyou.introduce()
iyou.age()

jbim = Singer('임재범', 1986)
jbim.introduce()
jbim.age()
