# %% 코딩 예제 08-14personfilter.py
# 회원 명단
users = [{'mail': 'thomas@gmail.com', 'name': '이 현식', 'gender': 'M'},
         {'mail': 'hint@hotmail.com', 'name': '이 현미', 'gender': 'F'},
         {'mail': 'jjh@gmail.com', 'name': '전 지현', 'gender': 'F'},
         {'mail': 'kiml79@naver.com', 'name': '김 태리', 'gender': 'F'},
         {'mail': 'hskang@naver.com', 'name': '강 한식', 'gender': 'M'}]

# 남성 검사 함수 
def is_man(user):
    return user["gender"] == "M"

# 남성 필터, 출력
for man in filter(is_man, users):
    print(man)
print()

# 여성 필터, 출력
for woman in filter(lambda u: u["gender"] == "F", users):
    print(woman)
print()

# 필터 변수    
filter_mail = filter(lambda u: u["mail"].endswith("@gmail.com"), users)
print(f'filter_mail = {filter_mail}') # 필터 변수 자체 출력    
print(list(filter_mail)) # 필터를 리스트로 생성해 출력
