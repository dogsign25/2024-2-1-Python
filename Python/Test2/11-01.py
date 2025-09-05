'''
클래스 Student를 pass 문장만 있도록 가자 ㅇ간단피 만든 후 메서드를 추가하고 객체를 만들어 다음과 같은 결과가 나오도록 프로그램을 작성하시오
-다음 함수를 만들어 클래스 Student의 메서드 info에 저장
    def info(self):
        print('대학: ' + self.univ +'이름: ' + self.name)
-클래스 Student 객체를 만들어 속성 name에 '이성실'저장 univ에 한국대학교 저장
-클래스 Student 객체에서 메서드 info 호출
'''

class Student:
    pass

def info(self):
    print('대학: ' + self.univ +' 이름: ' + self.name)

Student.info = info
s1 = Student()
s1.name = '이성실'
s1.univ = '한국대학교'
s1.info()