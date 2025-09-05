# %% ch05 딕셔너리와 집합

## Section 01 키와 값인 쌍의 나열인 딕셔너니

# %%
dict_data = {1: 'python', 2: 'java', 3:'C++'}
dict_data
type(dict_data)

books = {'C': 'Perfect C', 'Java': '우리들의 자바', 'Python': '배움터 파이썬'}
books, type(books) 


# %%
mycar =	{"brand": "현대", "model": "제네시스", "year": 2025}
coffeeprice = {'에스프레소': 3000, '아메리카노': 3000, '카페라떼': 3500}

# %%
data = {1: '일', 3.14: 2.71, (1, 2): '튜플', 'list': [1, 2, 3]}
data[3.14]
data[1]
data[0]

# %%
capitals = dict( [("미국", "Washington D.C."), ("이태리", "Rome"), ("영국", "London")] )
capitals = dict( [["미국", "Washington D.C."], ["이태리", "Rome"], ["영국", "London"]] )

capitals = dict( (("미국", "Washington D.C."), ("이태리", "Rome"), ("영국", "London")) )
capitals = dict( (["미국", "Washington D.C."], ["이태리", "Rome"], ["영국", "London"]) )
capitals

capitals = dict(미국="Washington D.C.", 이태리="Rome", 영국="London")
capitals
capitals['미국']
capitals[1]

# %%
lect = {} #빈 딕셔너리
lect

dict() #빈 딕셔너리
dict([]) #빈 딕셔너리
dict(()) #빈 딕셔너리

lect['강좌명'] = '인공지능 개론';
lect['개설년도'] = [2026, 1];
lect['학점시수'] = (3, 3);
lect['교수'] = '김민국';
lect

lect['교수'] = '김현호';
lect

# %% 코딩 예제 05-01-mydict.py
# 1. 빈 사전 생성
my_dictionary = {}
# 2. 항목 추가
my_dictionary["이름"] = "홍길동"
my_dictionary["나이"] = 30
my_dictionary["직업"] = "개발자"
# 3. 사전 출력
print(my_dictionary)

# 4. 특정 항목 값 참조
name = my_dictionary["이름"]
age = my_dictionary["나이"]
job = my_dictionary["직업"]
# 5. 값을 출력
print(f"이름: {name}")
print(f"나이: {age}")
print(f"직업: {job}")

# 6. 항목 업데이트
my_dictionary["나이"] = 31
# 7. 업데이트된 값 출력
print(f"업데이트된 나이: {my_dictionary['나이']}")

# %%
a = ('낮해', '밤별', '비눈')
dict(a)

list('낮해')

a = ('낮해물', '밤별', '비눈')
dict(a)

# %%
data = {}
data[(1, 2)] = ('JAN', "FEB")
data

data[[3, 4]] = ('MAR', "APR")

hash([1, 2])
hash({1:1, 2:4})

# %%
help(dict.fromkeys)
foods = dict.fromkeys(['milk', 'eggs']) 
foods
foods = dict.fromkeys(('milk', 'eggs'), 10) 
foods

# %% 코딩 예제 05-02-movielect.py
# 1. 지정된 키와 값으로 None 생성
property = ['이름', '나이', '직업']
person_info = dict.fromkeys(property)

# 2. 항목 수정
person_info['이름'] = '앨리스'
person_info['나이'] = 30
person_info['직업'] = '소프트웨어 엔지니어'

# 3. 딕셔너리 생성자를 사용하여 딕셔너리 초기화
movie = dict(title="인셉션", director="크리스토퍼 놀란", year=2010)

# 4. 딕셔너리 항목 출력
print(movie)
print(person_info)

# %%
city = dict(경기='수원', 전북='전주')
city
city.keys()

for key in city.keys():
    print(f'{key}: {city[key]}')  

for key in city:
    print(f'{key}: {city[key]}')  

# %%
city = dict(경기='수원', 전북='전주')
city.values()

for value in city.values():
    print(f'{value}')  

city.items()
for item in city.items():
    print(f'{item}')  

for item in city.items():
    print(f'{item[0]}, {item[1]}')  

for key, value in city.items():
    print(f'{key}, {value}')  

# %% 코딩 예제 05-03-seasondict.py
# 1. 사 계절의 한영 사전 형식 생성
season = {'봄': 'spring', '여름': 'summer', '가을': 'autumn', '겨울': 'winter'}

# 2. 사전에서 메소드 호출
print(season.keys())
print(season.items())
print(season.values())
print()

# 3. 메소드 keys()로 항목 순회
for key in season.keys():
    print(f'{key}: {season[key]}')
print()
# 4. 메소드 values()로 항목 순회
for value in season.values():
    print(f'{value}', end= ' ')
print()

# 5. 메소드 items()로 항목 순회
for item in season.items():
    print(f'{item[0]}, {item[1]}', end= ' ')
print()
# 6. 메소드 items()로 항목 순회
# 메소드 items()의 반환 값인 튜플을 한 변수에 저장한 경우, 항목 순회 2
for item in season.items():
    print('{} {}  '.format(*item), end= ' ')
print()

# %%
cities = {'대한민국':['부산', '인천'], '중국':['상하이', '북경'], '캐나다':['몬트리올', '오타와']}
cities['중국']
cities.get('대한민국')
cities['일본']
cities.get('일본')
cities.get('일본', '없어요!')

cities = {'대한민국':['부산', '인천'], '캐나다':['몬트리올', '오타와']}
cities.setdefault('일본')
cities
cities['일본']

cities = {'대한민국':['부산', '인천'], '캐나다':['몬트리올', '오타와']}
cities.setdefault('일본', ['동경', '나고야'])
cities
cities['일본']

cities = {'대한민국':['부산', '인천'], '캐나다':['몬트리올', '오타와']}
cities.setdefault('캐나다')

# %%
cities
cities.pop('중국')
cities

cities
cities.pop('일본')

cities
cities.pop('일본', '없어요!')

# %%
cities = {'대한민국':['부산', '인천'], '중국':['상하이', '북경']}
cities.popitem()
cities
cities.popitem()
cities

cities = {}
if cities:
    cities.popitem()
else:
    print(f'항목이 없어요')

cities
cities.popitem()

# %%
cities = {'대한민국':['부산', '인천'], '중국':['상하이', '북경']}
cities.clear()
cities

cities = {'대한민국':['부산', '인천'], '중국':['상하이', '북경']}
del cities
cities

cities = {'대한민국':['부산', '인천'], '중국':['상하이', '북경']}
del cities['중국']
cities

del( cities['대한민국'] )
cities

# %% 코딩 예제 05-04-setdefaultdict.py
# 1. 빈 사전 생성
my_dictionary = {}

# 2. setdefault() 메소드를 사용하여 값 추가
my_dictionary.setdefault("이름", "홍길동")
my_dictionary.setdefault("나이", 30)

# 3. 값 참조 및 출력
name = my_dictionary.get("이름")
age = my_dictionary.get("나이")
print(f"이름: {name}")
print(f"나이: {age}")

# 4. 값 업데이트
my_dictionary["나이"] = 31

# 5. pop() 메소드를 사용하여 항목 삭제
job = my_dictionary.pop("직업", "직업 정보 없음")
print(f"직업: {job}")

# 6. popitem() 메소드를 사용하여 마지막 항목 제거 및 반환
item = my_dictionary.popitem()
print(f"임의의 항목: {item}")

# 7. 사전 초기화 (clear() 메소드 사용)
my_dictionary.clear()
# 8. 빈 사전 확인
if not my_dictionary:
    print("빈 사전입니다.")
else:
    print("사전에 데이터가 있습니다.")

# %%
us_stock = {'GOOGL':849, 'MSFT':64}
other_us_stock = {'AAPL':136, 'AMZN':848}
us_stock.update(other_us_stock)
us_stock

us_stock + other_cities

us_stock
us_stock.update({'GOOGL':900})
us_stock

us_stock
us_stock.update(INTC=40, TSLA=250)
us_stock

# %%
stock1 = {'GOOGL':849, 'MSFT':64}
stock2 = {'AAPL':136, 'AMZN':848}
stock = {**stock1, **stock2}
stock

stock
len(stock)

# %% min() max()
subj = dict(영어=80, 수학=98, 화학=65)
subj

max(subj.values())
max(subj.keys())
max(subj)
max(subj, key=subj.get)

min(subj.keys())
min(subj)
min(subj, key=subj.get)

# %%
cp = {'한국':'서울', '중국':'북경', '독일':'베를린'}
'한국' in cp
'미국' in cp

if '미국' not in cp:
    cp['미국'] = '워싱턴 DC'
cp
             
# %% + 연산자 불가능
cities += {'독일':['뭔헨', '프랑크푸르트']}
other_cities = cities + {'독일':['뭔헨', '프랑크푸르트']}

# %% 코딩 예제 05-05-updatedict.py
# 1. 빈 사전 생성
my_dict = {}
# 2. 사전에 항목 추가
my_dict['이름'] = '철수'
my_dict['나이'] = 20
my_dict['성별'] = '남자'

# 3. 사전 항목 업데이트
my_dict.update({'나이': 21, '직업': '학생'})
# 4. 항목 확인
if '나이' in my_dict:
    print(f'나이: {my_dict["나이"]}')
else:
    print('나이 정보가 없습니다.')

# 5. 항목 제거
if '주소' not in my_dict:
    address = my_dict.pop('주소', '주소 정보 없음')
    print(f'주소: {address}')
# 6. 마지막에 추가된 항목 제거 및 반환
random_item = my_dict.popitem()
print(f'임의 항목 제거: {random_item}')
# 7. 사전 비우기
my_dict.clear()
if not my_dict:
    print('사전이 비어 있습니다.')

# 8. 기본값 설정하여 항목 가져오기
favorite_fruit = my_dict.get('좋아하는 과일', '데이터 없음')
print(f'좋아하는 과일: {favorite_fruit}')

# %% Section 02 중복과 순서가 없는 잡합

# %%
num_set = {1, 1, 2, 2, 3.4, 4, 5}
num_set
type(num_set)

# %%
tpl_set = {(1, 1), (2, 4), (3, 9)}
tpl_set

obj = {int, float, str, tuple}
obj

# %%
s1 = {[1, 2]}
s2 = {{1:1, 2:4}}
s3 = {{1}}

# %%
set([1, 2, 3, 1])
set((1.1, 2.2, 3.3))
set(['b', 'a'])

s = set('java')
s

{'java'}

for c in set('python'):
    print(c, end=' ')

set(range(5))

set([1, [2, 3]]) # 예외 발생

# %%
s = set()
type(s)
s

d = {}
type(d)

# %%
lst = [1, 2, 3, 1]
set(lst)

tpl = (1, 2, 3, 1)
set(tpl)

# %% 코딩 예제 05-06-onecharset.py
# 1. 집합 기호 {}로 원소 나열
nuts = {'밤', '잣'}
# 2. 내장 함수 set('문자열')
planets = set('해달별')
# 3. 내장 함수 set([])
fruits = set(['감', '귤'])

# 4. 집합 원소로 튜플과 문자열
things = {('밤', '잣'), ('감', '귤'), '해달'}
#things = {['밤', '잣'], ('감', '귤'), '해달'} #오류 발생

# 5. 집합 출력
print(nuts)
for i in nuts:
    print(i, end=' ')
print()

print(planets)
print(fruits)
print(things)

# %%
p1 = {'fortran', 'basic', 'cobol', 'c'}
p2 = {'python', 'kotlin'}
len(p1)
len(p2)

'fortran' in p1
'fortran' in p2
'python' not in p1

# %%
odd = {1, 3, 5}
odd.add(7)
odd

odd.clear()
odd

# %%
odd = {1, 3, 5}
odd.remove(3)
odd
odd.remove(9)

odd = {1, 3, 5}
odd.discard(3)
odd
odd.discard(9)

odd = {1, 3, 5}
odd.pop()
odd

empty = set()
empty.pop()

# %%
s1 = {1, 2, 3}
s2 = s1
id(s1), id(s2)
s2 is s1

s1 = {1, 2, 3}
s2 = s1.copy()
s2 is s1

# %% 코딩 예제 05-07-managesetmenu.py
# 1. 사용자 메뉴 추가 함수
def add_menu(menu_name):
    if menu_name not in menu_set:
        menu_set.add(menu_name)
        print(f"{menu_name}가(이) 메뉴에 추가되었습니다.")
    else:
        print(f"{menu_name}는(은) 이미 메뉴에 존재합니다.")

# 2. 사용자 메뉴 삭제 함수
def remove_menu(menu_name):
    if menu_name in menu_set:
        menu_set.remove(menu_name)
        print(f"{menu_name}가(이) 메뉴에서 삭제되었습니다.")
    else:
        print(f"{menu_name}는(은) 메뉴에 존재하지 않습니다.")

# 3. 음식 메뉴를 저장할 빈 set 생성
menu_set = set()

# 4. 초기 메뉴 목록 추가
menu_set.add("피자")
menu_set.add("스파게티")
menu_set.add("햄버거")

# 5. 초기 메뉴 목록 출력
print("현재 메뉴 목록:", menu_set)

# 6. 사용자가 메뉴 추가 및 삭제
add_menu("스시")
add_menu("피자")
remove_menu("햄버거")

# 7. 최종 메뉴 목록 출력
print("최종 메뉴 목록:", menu_set)

# %%
a = {1, 2, 3}
b = {2, 3, 4}
a | b
a.union(b)
a

a.update(b)
a
# %%
a = {1, 2, 3}
b = {2, 3, 4}
a & b
a.intersection(b)
a

a.intersection_update(b)
a

# %%
a = {1, 2, 3}
b = {2, 3, 4}
a - b
a.difference(b)
a

a.difference_update(b)
a

a = {1, 2, 3}
b = {2, 3, 4}
a - b
b - a 

# %%
a = {1, 2, 3}
b = {2, 3, 4}
a ^ b
a.symmetric_difference(b)
a

a.symmetric_difference_update(b)
a

# %%
A = set('abcd'); B = set('cde')
A |= B # A.update(B)
A

A = set('abcd'); B = set('cde')
A &= B # A.update(B)
A

A = set('abcd'); B = set('cde')
A -= B # A.update(B)
A

A = set('abcd'); B = set('cde')
A ^= B # A.update(B)
A

# %% 05-08-setfriends.py
# 1. 두 명의 친구 목록을 합친 후 중복된 친구를 제거합니다.
friend_list1 = {"Alice", "Bob", "Charlie", "David"}
friend_list2 = {"Charlie", "Eve", "Frank", "Alice"}
combined_friends = friend_list1.union(friend_list2)
print("모든 친구:", combined_friends)

# 2. 두 명의 친구 목록에서 공통된 친구를 찾습니다.
common_friends = friend_list1.intersection(friend_list2)
print("공통된 친구:", common_friends)

# 3. 첫 번째 친구 목록에서 두 번째 친구 목록에 없는 친구를 찾습니다.
unique_to_list1 = friend_list1.difference(friend_list2)
print("첫 번째 목록에만 있는 친구:", unique_to_list1)

# 4. 두 명의 친구 목록에서 중복된 친구를 제거합니다.
unique_friends = friend_list1.symmetric_difference(friend_list2)
print("중복 제거된 친구 목록:", unique_friends)

# 5. 선호하는 색깔을 입력하고, 두 명의 친구 중에서 공통된 취향을 가진 친구를 찾습니다.
my_colors = {"Blue", "Green", "Red"}
friend1_colors = {"Blue", "Green", "Yellow"}
friend2_colors = {"Red", "Green", "Blue"}

common_color_friends1 = friend1_colors.intersection(my_colors)
common_color_friends2 = friend2_colors.intersection(my_colors)
print("첫 번째 친구의 공통된 취향:", common_color_friends1)
print("두 번째 친구의 공통된 취향:", common_color_friends2)

# %%
fs = frozenset([1, 2, 2, 3])
fs
fs.add(4)

dir(frozenset)
dir(set)

# %%
set([1, {3.14, 2.71}])

fs = frozenset([3.14, 2.71])
fs
set([1, fs])

{{1, 2}: '정수', {3.14, 2.71}: '실수'}

integer = frozenset({1, 2})
real = frozenset({3.14, 2.71})
number = {integer: '정수', real: '실수'}
number[integer]
number[{1, 2}]
number[integer]

# %% 05-09-frozenset.py
# 1. 가변(set) 목록 생성
shopping_list = set(["사과", "바나나", "우유", "빵"])
print("가변 목록(set):", shopping_list)

# 2. 가변 목록에 물건 추가
shopping_list.add("치즈")
print("가변 목록(set)에 치즈 추가:", shopping_list)

# 3. 가변 목록에서 물건 제거
shopping_list.remove("우유")
print("가변 목록(set)에서 우유 제거:", shopping_list)

# 4. 불변(frozenset) 목록 생성
immutable_shopping_list = frozenset(["사과", "바나나", "우유", "빵"])
print("불변 목록(frozenset):", immutable_shopping_list)

# 불변 목록은 수정 불가능하므로 다음 줄은 오류를 발생시킵니다.
# immutable_shopping_list.add("치즈")

# 5. 불변 목록을 사용한 집합 연산
new_shopping_list = frozenset(["치즈", "물", "사과", "바나나"])
union_result = immutable_shopping_list | new_shopping_list  # 합집합
intersection_result = immutable_shopping_list & new_shopping_list  # 교집합
print("불변 목록(frozenset)을 사용한 집합 연산 - 합집합:", union_result)
print("불변 목록(frozenset)을 사용한 집합 연산 - 교집합:", intersection_result)

# %% Section 03 내장 함수 zip()과 enumerate()

# %% zip()
data = zip('abcdefg', range(3), [1, 2, 3, 4])
data, type(data)
list(data)

a = ['FTP', 'telnet', 'SMTP', 'DNS']
b = (20, 23, 25, 53)

list(zip(a, b))
tuple(zip(a, b))

list(zip('ABCD', a, b))

for t in zip(a, b):
    print(f'서비스: {t[0]} -> 포트: {t[1]}')

tuple(zip('abcd', 'XY'))
tuple(zip('abcd', 'XY', strict=True))

list(zip({3, 2, 1}, [1, 4, 9]))

# %%
fields = ['name', 'age', 'job']
values = ['홍길동', '25', 'Python Developer']

he = dict(zip(fields, values))
he

field = ['job']
new_job = ['Data Scientist']
he.update(dict(zip(field, new_job)))
he

# %% 예제 코딩 05-10-userzips.py
# 1. Two lists 생성
names = ['철수', '영희', '민수']
ages = [25, 22, 30]

# 2. zip() 함수를 사용하여 리스트를 사전으로 묶기
user_info = dict(zip(names, ages))

# 3. 사용자 정보 출력
for name, age in user_info.items():
    print(f'{name}: {age}세')

# 4. 새로운 사용자 정보 추가
user_info['지영'] = 28
# 5. 사용자 정보 수정
user_info['철수'] = 26

# 6. 사용자 정보 삭제
if '민수' in user_info:
    del user_info['민수']

# 7. 모든 사용자의 나이 합계 계산
total_age = sum(user_info.values())

# 8. 사용자 정보 출력
print("\n사용자 정보:")
for name, age in user_info.items():
    print(f'{name}: {age}세')
# 9. 사용자 나이 정보 출력
print(f'\n나이 합계: {total_age}세')

'''
# 8. 가장 나이가 많은 사용자 찾기
oldest_user = max(user_info, key=user_info.get)
# 9. 가장 나이가 적은 사용자 찾기
youngest_user = min(user_info, key=user_info.get)
print(f'가장 나이가 많은 사용자: {oldest_user}')
print(f'가장 나이가 적은 사용자: {youngest_user}')

# 7. 나이가 25세 이하인 사용자 필터링
young_users = {name: age for name, age in user_info.items() if age <= 25}

# 12. 결과 출력
print("\n나이가 25세 이하인 사용자:")
for name, age in young_users.items():
    print(f'{name}: {age}세')
'''
# %%
pl = ['pyhon', 'C', 'java']
enumerate(pl)
list(enumerate(pl))

list(enumerate(pl, start = 1))

lst = 'python'
list(enumerate(lst))

# %%
seasons = ("Spring", "Summer", "Fall", "Winter")
for season in enumerate(seasons, start=1):
    print(f'{season[0]}: {season[1]}')
    print('{}: {}'.format(*season))

seasons = ("Spring", "Summer", "Fall", "Winter")
for i, season in enumerate(seasons, start=1):
    print(f'{i}: {season}')

# %% 코딩 예제 05-11-enumfruits.py
# 1. 리스트 생성
fruits = ['사과', '바나나', '딸기', '포도']
# 2. enumerate() 함수를 사용하여 인덱스와 함께 목록을 나열
indexed_fruits = list(enumerate(fruits, start=1))

# 3. 인덱스와 과일로 사전 생성
fruits_dict = dict(indexed_fruits)
# 4. 인덱스와 과일 사전 출력
for index, fruit in indexed_fruits:
    print(f'{index}: {fruit}')

# 5. 사용자로부터 선택한 과일의 인덱스 입력 받기
choice = int(input('원하는 과일의 인덱스를 입력하세요: '))
# 6. 선택한 과일 확인
if choice in fruits_dict:
    selected_fruit = fruits_dict[choice]
    print(f'선택한 과일은 {selected_fruit}입니다.')
else:
    print('유효한 인덱스가 아닙니다.')

# 7. 새로운 과일 추가
new_fruit = input('새로운 과일을 입력하세요: ')
next_index = len(fruits_dict) + 1
fruits_dict[next_index] = new_fruit

# 8. 새로운 과일을 목록에 추가
fruits.append(new_fruit)

# 9. 업데이트된 인덱스와 과일 사전 출력
print('\n업데이트된 인덱스와 과일:')
for index, fruit in fruits_dict.items():
    print(f'{index}: {fruit}')
# 10. 업데이트된 과일 목록 출력
print('\n업데이트된 과일 목록:')
for fruit in fruits:
    print(fruit)

#########################################################################

# %% 추가 코드
sample_dict = {
    'Physics': 82,
    'Math': 65,
    'History': 75
}

min(sample_dict)
min(sample_dict, key=sample_dict.get)
min(sample_dict.values())
