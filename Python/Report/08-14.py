#  map()에서 각각의 문자열을 함수 list를 적용
users = [
    {'mail': 'thomas@gmail.com','name' : '이 현식', 'gender':'M'},
    {'mail': 'hint@hotmail.com','name' : '이 현미', 'gender':'F'},
    {'mail': 'jjh@gmail.com','name' : '전 지현', 'gender':'F'},
    {'mail': 'kim179@naver.com','name' : '김 태리', 'gender':'F'},
    {'mail': 'hskang@naver.com','name' : '강 한식', 'gender':'M'},
]

def is_man(user):
    return user["gender"] == "M"

for man in filter(is_man,users):
    print(man)
print()

for woman in filter(lambda u : u["gender"] == 'F',users):
    print(woman)
print()

filter_mail = filter(lambda u : u['mail'].endswith('@gmail.com'),users)
print(f'filter_mail = {filter_mail}')
print(list(filter_mail))