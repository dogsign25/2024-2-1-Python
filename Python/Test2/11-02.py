'''
다음을 만족하는 클래스 Student를 작성하여 다음과 같은 결과가 나오도록 프로그램을 작성하시오
- 초기화 메서드의 인자는 이름,학과,중간점수,기말점수를 저장하는 name,dept,mid,final
-문자열화 메서드 __str__ 구현
- 메서드 grade()는 두 점수의 평균이 90이상이면 A, 80이상이면 B, 70이상이면 C, 60이상이면 D, 그 이하면 F를 반환
- 클래스 Student 객체 하나를 만들어 메서드와 grade()메서드 호출
'''
class Student:
    def __init__(self,name,dept,mid,final):
        self.name = name
        self.dept = dept
        self.mid = mid
        self.final = final

    def __str__(self):
        return f'학과: {self.dept}, 이름: {self.name}, 중간: {self.mid}, 기말: {self.final}'
    
    def grade(self):
        avg = (self.mid+self.final)/2
        if avg > 90:
            return 'A'
        elif avg > 80:
            return 'B'
        elif avg > 70:
            return 'C'
        elif avg > 60:
            return 'D'
        else:
            return 'F'
    
s1 = Student('김경철','기계학과',89,90)
print(s1)
print(f'학점 : {s1.grade()}')


