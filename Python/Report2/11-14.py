class Person:
    def hello(self):
        print('안녕, 나는 사람이야.')

class Student(Person):
    def hello(self):
        print('안녕, 나는 학생이야.')

class Employee(Person):
    def hello(self):
        print('안녕, 나는 직원이야.')

class Assistant(Student, Employee):
    pass

print(Assistant.__mro__)
print(Assistant.mro())

i = Assistant()
i.hello()