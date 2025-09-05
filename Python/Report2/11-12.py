class Person:
    def do(self):
        print('사람은 무언가 해야 합니다')
    
class Student(Person):
    def do(self):
        print('공부하는 학생입니다')
        super().do()

class Employee(Person):
    def do(self):
        print('일하는 직원입니다')
        super().do()

class Assistant(Student, Employee):
    def do(self):
        print('학생을 도와주는 조교입니다')
        super().do()

i = Assistant()
i.do()