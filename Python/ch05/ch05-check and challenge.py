# ==========================
# ====== 학습내용 점검 ======
# ==========================

# %% checks learning contents

# %% 1
{1;1, 2;4, 3;9}
(1:1, 2:4, 3:9)
{1::1, 2::4, 3::9}
dict(1:1, 2:4, 3:9)
dict([1:1, 2:4, 3:9])
dict([1, 2, 3])
dict(1=1, 2=4, 3=9)
dict('월'=monday, '화'=tuesday, '수'=wednesday)

# 정딥
{1;1, 2;4, 3;9}
{1:1, 2:4, 3:9}
{1:1, 2:4, 3:9}
dict({1:1, 2:4, 3:9})
dict([(1, 1), (2, 4), (3, 9)])
dict(((1, 1), (2, 4), (3, 9)))
dict(([1, 1], [2, 4], [3, 9]))
dict(월='monday', 화='tuesday', 수='wednesday')


# %% 2
a = dict([(1, 'java'), (2, 'python'), (3, 'kotlin')])
b = { 'apple': 2, 'orange': 3, 'grape': 4 }

print(a[3])
print(a[1])
print(b['apple'])
print(b['grape'])
print(list(a.items()))
print(list(a.keys()))
print(list(b.values()))
print(len(b))

# %% 3
cprice = {'에스프레소': 2500, '아메리카노': 2800, '카페라떼': 3200}
print(cprice['에스프레소'])
print(cprice.get('카페라떼'))
print(cprice.get('카푸치노'))
print(cprice.pop('아메리카노'))
print(cprice)

age = {'손흥수':25, '김연수':34, '김훈엽':45}
age['손흥수'] = 26
age['엄성희'] = 28
print(age['손흥수'])
print(cprice.get('김훈연', '모르겠어요'))
print(age.setdefault('김지연'))
print(len(age))
print(age)

# %% 4
{1, 3, [2]}
{1, 'py', {2}}
{1, 3.6, {2:4}}
set(1, 2, 3)
set([1, [2, 3]])

# %% 5
A = set(range(1, 5))
B = set(range(3, 6))

print(A | B)
print(A & B)
print(A - B)
print(A ^ B)
print(A.union(B))
print(A.intersection(B))
print(A.difference(B))
print(A.symmetric_difference(B))

#%%
# 객관식 4번 다음 중에서 오류가 발생하는 것은?
set([1, 2, 3])
set((1, 2, 3))
set(range(1, 4))
set(1, 2, 3)

# 객관식 2번, 다음 중에서 결과가 다른 것은?
{}
set()
dict()
dict([])

# 객관식 1번, 다음 중에서 바른 문장은?
{frozenset(): 1}
{[]: 1}
{set(): 1}
{dict(): 1}

# 객관식 4번, 다음 중에서 결과가 다른 것은?
set('123')
set(list('123'))
set(tuple('123'))
{'123'}

# =============================
# ====== 도전! 프로그래밍 ======
# =============================

# %% 5장 도전 프로그래밍(Challenge Programming)

# %% 1
keys = ['Ten', 'Twenty', 'Thirty']
values = [10, 20, 30]

res_dict = dict(zip(keys, values))
print(res_dict)

# %% 2
sample_dict = {'a': 100, 'b': 200, 'c': 300}

# 사용자로부터 값을 입력 받음
value_to_check = int(input("확인할 값을 입력하세요: "))

# 사전에 값이 있는지 확인
if value_to_check in sample_dict.values():
    print(f"{value_to_check} (은)는 사전에 포함되어 있습니다.")
else:
    print(f"{value_to_check} (은)는 사전에 포함되어 있지 않습니다.")

# %% 3
sample_dict = { 'Physics': 82, 'Math': 65, 'history': 75 }

# 최소 값을 갖는 키와 값을 찾음
min_key = min(sample_dict, key=sample_dict.get)
min_value = sample_dict[min_key]

# 결과 출력
print(f"최소 값을 갖는 키: {min_key}")
print(f"최소 값을 갖는 값: {min_value}")

# %% 3-1
sample_dict = { 'Physics': 82, 'Math': 65, 'history': 75 }
min_key = None
min_value = None

for key, value in sample_dict.items():
    if min_value is None or value < min_value:
        min_key = key
        min_value = value

if min_key is not None:
    print(f"최소 값을 갖는 키: {min_key}")
    print(f"최소 값을 갖는 값: {min_value}")
else:
    print("사전이 비어있습니다.")

# %% 4 
stocks = { '삼성에스디에스': 242000,
           '삼성전자': 47000 }
stocks['엔씨소프트'] = 52600
stocks['핸디소프트'] = 5120
stocks.update(dict(골프존=215000, 기아=56300))
print(stocks)

while True:
    which = input("주식 이름 ? ")
    if which in stocks:
        print('{}: {}'.format(which, stocks[which]))
    else:
        print('주식 이름이 없습니다.')
        break

# %% 5
# 식료품 가게 가격표 사전
grocery_prices = {
    '사과': 2000,
    '바나나': 1500,
    '오이': 1000,
    '당근': 1200,
    '감자': 1800,
    '양파': 1600,
}

# 가격표 출력
def print_price_list():
    print("상품 목록 및 가격:")
    for item, price in grocery_prices.items():
        print(f"{item}: {price}원")

# 상품 가격 검색
def search_price(item):
    if item in grocery_prices:
        print(f"{item}의 가격은 {grocery_prices[item]}원입니다.")
    else:
        print(f"{item}은(는) 가게에 없는 상품입니다.")

# 가격 업데이트
def update_price(item, price):
    if item in grocery_prices:
        grocery_prices[item] = price
        print(f"{item}의 가격이 {price}원으로 업데이트되었습니다.")
    else:
        print(f"{item}은(는) 가게에 없는 상품입니다. 가격을 추가하려면 'add_price' 함수를 사용하세요.")

# 상품 추가
def add_price(item, price):
    if item not in grocery_prices:
        grocery_prices[item] = price
        print(f"{item}이(가) 가격표에 추가되었습니다.")

while True:
    print("\n원하는 작업을 선택하세요:")
    print("1. 가격표 출력")
    print("2. 상품 가격 검색")
    print("3. 가격 업데이트")
    print("4. 상품 추가")
    print("5. 종료")

    choice = input("선택: ")

    if choice == '1':
        print_price_list()
    elif choice == '2':
        item = input("가격을 검색할 상품 이름을 입력하세요: ")
        search_price(item)
    elif choice == '3':
        item = input("가격을 업데이트할 상품 이름을 입력하세요: ")
        price = int(input("새로운 가격을 입력하세요: "))
        update_price(item, price)
    elif choice == '4':
        item = input("추가할 상품 이름을 입력하세요: ")
        price = int(input("상품의 가격을 입력하세요: "))
        add_price(item, price)
    elif choice == '5':
        break
    else:
        print("올바른 선택을 하지 않았습니다. 다시 선택하세요.")

# %% 6 
fruits = ['apple', 'banana', 'grapes', 'pear']
prices = (1000, 500, 1200, 1500)

fp = zip(fruits, prices)
dic = dict(fp)
print(dic)
print()

for i, item in enumerate(dic, 1):
    print(i, item, '가격:', dic[item])

# %% 7
# 대학 수업 시간표 관리 예제
my_schedule = set()  # 빈 집합 생성

# 수업 추가
my_schedule.add("수학 101: 월 10:00-11:30")
my_schedule.add("영어 201: 화 13:00-14:30")

while True:
    print("\n원하는 작업을 선택하세요:")
    print("1. 현재 시간표 출력")
    print("2. 수업 추가")
    print("3. 수업 삭제")
    print("4. 종료")

    choice = input("선택: ")

    if choice == '1':
        print("\n현재 수업 시간표:")
        for class_info in my_schedule:
            print(class_info)
    elif choice == '2':
        new_class = input("추가할 수업 정보를 입력하세요 (예: '과학 101: 월 14:00-15:30'): ")
        if new_class not in my_schedule:
            my_schedule.add(new_class)
            print(f"{new_class}가 시간표에 추가되었습니다.")
        else:
            print(f"{new_class}는 이미 시간표에 있습니다.")
    elif choice == '3':
        class_to_remove = input("삭제할 수업 정보를 입력하세요: ")
        if class_to_remove in my_schedule:
            my_schedule.remove(class_to_remove)
            print(f"{class_to_remove}가 시간표에서 삭제되었습니다.")
        else:
            print(f"{class_to_remove}는 시간표에 없습니다.")
    elif choice == '4':
        print(' 종료 '.center(30, '='))
        break
    else:
        print("올바른 선택을 하지 않았습니다. 다시 선택하세요.")

# %% 7
# 대학 수업 시간표 관리 예제
my_schedule = set()  # 빈 집합 생성

# 수업 추가
my_schedule.add("수학 101: 월 10:00-11:30")
my_schedule.add("영어 201: 화 13:00-14:30")
my_schedule.add("물리학 301: 월 10:00-11:30")  # 중복 강의

# 현재 시간표 출력
print("현재 수업 시간표:")
for class_info in my_schedule:
    print(class_info)

# 새로운 수업 추가
new_class = "통계학 202: 목 15:00-16:30"
if new_class not in my_schedule:
    my_schedule.add(new_class)
    print(f"{new_class}가 시간표에 추가되었습니다.")
else:
    print(f"{new_class}는 이미 시간표에 있습니다.")

# 시간표에서 수업 삭제
class_to_remove = "영어 201: 화 13:00-14:30"
if class_to_remove in my_schedule:
    my_schedule.remove(class_to_remove)
    print(f"{class_to_remove}가 시간표에서 삭제되었습니다.")
else:
    print(f"{class_to_remove}는 시간표에 없습니다.")

# 최종 시간표 출력
print("\n최종 수업 시간표:")
for class_info in my_schedule:
    print(class_info)

# %% 8 
from random import randint
from random import sample

A = set(sample(list(range(1, 21)), 5))
B = set(sample(list(range(1, 21)), 5))
print('A = {} '.format(A))
print('B = {} '.format(B))
print()

print('A | B = {} '.format(A | B))
print('A & B = {} '.format(A & B))
print('A - B = {} '.format(A - B))
print('A ^ B = {} '.format(A ^ B))

# %% 종료	