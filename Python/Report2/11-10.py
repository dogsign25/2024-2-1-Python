import datetime

class Singer:
    def __init__(self, name, debut):
        self.name = name
        self.debut = debut

    def introduce(self):
        print(f'안녕하세요, 가수 {self.name}입니다')
    
    def age(self):
        year = datetime.date.today().year
        print(f'데뷔한 지 {(year - self.debut + 1)}년이 되었네요')
    
class KPopGroup(Singer):
    def __init__(self,name,debut,cnt):
        super().__init__(name, debut)
        self.cnt = cnt

    def introduce(self):
        super().introduce()
        print(f'우린 KPop 그룹으로 {self.cnt}명입니다')

bts = KPopGroup('BTS', 2013, 7)
bts.introduce()
bts.age()