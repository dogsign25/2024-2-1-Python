# %% 단원 3

# %% 1절 함수 기초

# %%
print('안녕, 현수!')
print('안녕, 수희!')
print('안녕, 지수!')

# %% 함수
def greet():
    print('안녕, 현수!')
    print('안녕, 수희!')
    print('안녕, 지수!')

greet()
# %%
def greet(name):
    print(f'안녕, {name}!')

greet('현수')
greet('수희')
greet('지수')
greet('모든 친구들')

# %% 반환 값 None
def greet(name):
    print(f'안녕, {name}!')

print(greet('모든 친구들'))

# %%
area = 24
print(f'{area} 평은 {area*3.3:.2f} 제곱미터')
area = 32
print(f'{area} 평은 {area*3.3:.2f} 제곱미터')

# %%
def toArea(pg):
    return pg * 3.3 

toArea(16)

pg = 24
print(f'{pg} 평은 {toArea(pg):.2f} 제곱미터')
pg = 32
print(f'{pg} 평은 {toArea(pg):.2f} 제곱미터')

# %% 코딩 예제 03-01-tempfunction.py
# 섭씨를 화씨로 변환하는 함수 정의
def c_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit

# 화씨를 섭씨로 변환하는 함수 정의
def f_to_celsius(fahrenheit):
    celsius = (fahrenheit - 32) * 5/9
    return celsius

# 사용자로부터 섭씨 온도 입력 받기
celsius = float(input("섭씨 온도를 입력하세요: "))
# 함수 호출하여 섭씨를 화씨로 변환
fahrenheit = c_to_fahrenheit(celsius)
# 결과 출력
print(f"{celsius}도는 화씨로 {fahrenheit}도 입니다.")

# 사용자로부터 화씨 온도 입력 받기
fahrenheit = float(input("화씨 온도를 입력하세요: "))
# 함수 호출하여 섭씨를 화씨로 변환
celsius = f_to_celsius(fahrenheit)
# 결과 출력
print(f"{fahrenheit}도는 화씨로 {celsius}도 입니다.")

# %% 람다 함수

# %%
# 함수 정의
def hello():
    print('안녕')

print(type(hello))

# 정의된 함수 주소 출력
print(hello)
print(id(hello))

# 함수 호출
print(hello())

# 함수 대입
my_hello = hello
my_hello()

id(my_hello), id(hello)

# %%
# 람다 함수 정의
lambda : print('안녕')

# 람다 함수 정의와 호출
(lambda : print('안녕'))()

my_hello = lambda : print('안녕')
my_hello()
print(my_hello, type(my_hello))

print(my_hello())

# %%
# 함수 정의
def toArea(pg):
    return pg * 3.3 

# 람다 함수 정의
lambda pg: pg * 3.3

# 람다 함수 호출
(lambda pg: pg * 3.3)(24)

# 람다 함수 호출
print(f'{(lambda pg: pg * 3.3)(24)}')

# %%
# 람다 함수 정의
pyeong_to_ms = lambda pg: f'{pg} 평은 {pg*3.3:.2f} 제곱미터'

# 람다 함수 호출
print(pyeong_to_ms(24))
print(pyeong_to_ms(32))

# %% 코딩 예제 03-02-lambdafunc.py
# 람다 함수 정의와 저장
add1 = lambda x: x + 1
add2 = lambda x, y: x + y
mult2 = lambda x, y: x * y

# 람다 함수 호출
a, b = 10, 5
print(f'{a} + {1} -> {add1(a)}')
print(f'{a} + {b} -> {add2(a, b)}')
print(f'{a} * {b} -> {mult2(a, b)}')

# %% 내장 함수
help(abs)

abs(-7)
abs(-3.875)
abs(3 - 4j) # math.sqrt(3 ** 2 + 4 ** 2)

pow(2, 4)
pow(2.3, 3.2)

round(3.141592)
round(3.141592, 3)

divmod(20, 6)

min(3.4, 5, 2)
max(3.4, 5, 2)

min([10, 2, 1])
max([10, 2, 1])

sum((1, 2, 3))
sum([1, 2, 3], 4)
sum([1, 2, 3], start=4.5)

help(sum)
# sum(1, 2, 3)

# %% 진수 관련 내장 함수
bin(15)
oct(15)
hex(15)

format(15) # 그대로 문자열로 
format(15, 'b') # 2진수 문자열로
format(15, 'o') # 8진수 문자열로
format(15, 'x') # 16진수 문자열로

# %% 코딩 예제 03-03-format.py
n = 123456789
# , 삽입된 문자
print(format(n, ','))

n = 0.00123456789
# 지수형 
print(format(n, 'E'))

n = 0.1234
# 백분율
print(format(n, '%'))

# %%
lst = [5, 3, 9, 8]
sorted(lst)
sorted(lst, reverse=True)

list(sorted({3, 2, 1}))

reversed(lst)
list(reversed(lst))

# %%
# 문자열 리스트 정렬 예제
words = ["apple", "cherry", "date", "fig"]

# 일반 알파벳 순 기준으로 문자열 리스트 정렬
sorted_alphabet = sorted(words)
print(sorted_alphabet)

# 길이를 기준으로 문자열 리스트 정렬
sorted_length = sorted(words, key=len)
print(sorted_length)

# %% 코딩 예제 03-04-sortedkey.py
# 프로그래밍 언어와 개발년도를 튜플로 리스트 구성 
pl = [('basic', 1964), ('java', 1995), ('kotlin', 2016), ('python', 1991), ('c', 1972)]

# 리스트의 원 순서로 
print(pl)
# 프로그래밍 언어의 알파벳 순으로 정렬
print(sorted(pl))

# 프로그래밍 언어의 알파벳 순으로 정렬
print(sorted(pl, key= lambda lang: lang[0]))
# 프로그래밍 언어의 개발 순으로 정렬
print(sorted(pl, key= lambda lang: lang[1]))
# 프로그래밍 언어의 이름 길이 순으로 정렬
print(sorted(pl, key= lambda lang: len(lang[0])))

# %%
all([3, 7 >= 4, 'py' in 'python', 3 % 2])
all('')
all([])
all({})

# %%
bool(''), bool(' ')
all(['']), all(['', '']), 
all([' ']), all([' ', ' ']), 

# %%
any([0, 10 >= 1, ''])
any('')
any([])
any({})

# %% 코딩 예제 03-05-anyall.py
lst1 = [0, 1, 0, 0, 0, 0]
# any(a list with at least one non-zero entry) returns True
print(any(lst1), all(lst1))

lst2 = [0, 0.0, 0, 0.0, 0]
# any(a list of zeros) returns False
print(any(lst2), all(lst2))

lst3 = [True, False, False]
# any(a list with at least one True value) returns True
print(any(lst3), all(lst3))

lst4 = ["","","code more"]
# any(a list with at least one non-empty string) returns True
print(any(lst4), all(lst4))

lst5 = ["","",""]
# any(a list of empty strings) returns False
print(any(lst5), all(lst5))

# %% 2절 조건에 따른 선택 if

# %% if
credits = 10
if credits < 12:
    print('한 학기 수강 학점이 부족합니다.') 

# 한 줄로 작성하지 말도록 권고 
if credits < 12: print('한 학기 수강 학점이 부족합니다.') 

speed = 55
if 40 <= speed <= 60:
    print(f'현재 속도 {speed}는 적정 합니다.')

# %%
temperature = 34
if 33 <= temperature:
    print(f'폭염에 주의하세요.')
else:
    print(f'기온 {temperature}도 입니다.')

# %%
age = 20
if age >= 70:
    print('노인')
elif age >= 20:
    print('성인')
elif age >= 12:
    print('청소년')
elif age >= 6:
    print('어린이')
elif age >= 1:
    print('유아')
else:
    print('영아')    

# %% 코딩 에제 03-06-convertifelse.py
# 단위 변환 함수 정의
def celsius_to_fahrenheit(celsius):
    """섭씨 온도를 화씨 온도로 변환하는 함수"""
    return (celsius * 9/5) + 32

def kilometers_to_miles(kilometers):
    """킬로미터를 마일로 변환하는 함수"""
    return kilometers * 0.621371

def pounds_to_kilograms(pounds):
    """파운드를 킬로그램으로 변환하는 함수"""
    return pounds * 0.453592


# 사용자로부터 함수 선택
print("다음 중 원하는 변환을 선택하세요:")
print("1. 섭씨를 화씨로 변환")
print("2. 킬로미터를 마일로 변환")
print("3. 파운드를 킬로그램으로 변환")

choice = int(input("번호를 입력하세요: "))
# 선택한 함수를 호출하여 결과 출력
if 1 <= choice <= 3:
    # 선택한 함수에서 입력 받기
    input_value = float(input("변환할 값을 입력하세요: "))
    result = 0
    if choice == 1:
        result = celsius_to_fahrenheit(input_value)
    elif choice == 2:    
        result = kilometers_to_miles(input_value)
    elif choice == 3:    
        result = pounds_to_kilograms(input_value)
    print(f"변환 결과: {result:.2f}")
else:
    print("올바른 번호를 선택하세요.")

'''
# 단위 변환 함수를 리스트에 저장
result = conversion_functions[choice - 1](input_value)
functions = [celsius_to_fahrenheit, kilometers_to_miles, pounds_to_kilograms]
'''

# %% conditional if 
is_sunny = True
play = '놀이공원 가기' if is_sunny else '집에서 놀기'
print(play)

# %%
is_sunny = False
print('놀이공원 가기') if is_sunny else print('집에서 놀기')

# %%
point = 85
grade = 'C' if point < 80 else 'B' if point < 90 else 'A'
print(grade)

age = 5
age_grade = '노인' if age >= 70 else \
            '성인' if age >= 20 else \
            '청소년' if age >= 12 else \
            '어린이' if age >= 6 else \
            '유아' if age >= 1 else \
            '영아'
print(age_grade)

# %%
credits = 11
if credits < 12: print('한 학기 수강 학점이 부족합니다.') 

credits = 10
if credits < 12: print('학점이 부족합니다.'); print('최소 학점: 12')

credits = 15
if credits < 12: print('학점이 부족합니다.'); print('최소 학점: 12')
else: print(f'신청 학점: {credits}'); print('학점이 적정합니다.')

#%%
num = 1
if num == 0: print('해'); print('달'); print('별');
elif num == 1: print('눈'); print('코'); print('잎');
elif num == 2: print('소'); print('말'); print('양');
else: print('꽃'); print('비'); print('씨');

# %% 코딩 예제 03-07-minmax.py
# 사용자로부터 두 개의 숫자 입력 받기
num1 = float(input("첫 번째 숫자를 입력하세요: "))
num2 = float(input("두 번째 숫자를 입력하세요: "))

# 큰 수 판별하여 출력
result = num1 if num1 > num2 else num2
print(f"두 숫자 중 큰 수는 {result}입니다.")

# 작은 수 판별하여 출력
if num1 > num2: result = num2
else: result = num1
print(f"두 숫자 중 작은 수는 {result}입니다.")

# %% 3절 반복 구문 for in과 while
 
# %%
for i in [1, 2, 3]:
    print(i)
else: 
    print('리스트의 모든 항목에 대해 반복 종료!')

for i in [1, 2, 3]:
    print(i)

fruits = ("apple", "banana", "grape")
for one in fruits:
  print(one)

languages = {'Swift', 'Python', 'Go', 'Java'}
for lang in languages:
    print(lang)

languages = {'Swift': 2014, 'Python': 1991, 'Go': 2009, 'Java': 1995}
for lang in languages:
    print(lang)

for lang in languages:
    print(languages[lang])

for c in 'python':
    print(c, end=' ')

# %% 코딩 예제 03-08-chartograph.py # for 루프로 문자의 그래프 그리기
s = 'python'

for char in s:
    print(f'{char}: ', end=' ')
    print("*" * (ord(char) - ord("a") + 1))
    # print(f'{"*" * (ord(char) - ord("a") + 1)}')

# %% type range()

r = range(6) # 0, 1, 2, 3, 4, 5 
print(r, type(r))

print(r.start, r.step, r.stop)

list(range(6))
tuple(range(6))
# %%
for i in range(5):
    print(i, end = ' ')

for i in range(1, 10):
    print(i, end = ' ')
# %%
for _ in range(5, 0, -1):
    print(_,  end = ' ')

for _ in range(10, -10, -5):
    print(_,  end = ' ')

# %% 좀 더 알아봅시다! 
list(range(4))
list(range(6, 10))
list(range(10, 20, 2))

# %% 코딩 예제 03-09-nameforlist.py
# 빈 목록 생성
name_list = []

# 사용자로부터 이름 입력받기
num_names = int(input("입력할 이름의 수를 입력하세요: "))

for i in range(num_names):
    name = input(f"{i+1}. 이름을 입력하세요: ")
    name_list.append(name)  # 이름을 목록에 추가

# 알파벳 순으로 정렬
name_list.sort() # 리스트의 정렬

# 정렬된 이름 목록 출력
print("\n입력한 이름들(문자 순):")
for name in name_list:
    print(f"{name}")

# %% while
n = 4
while 1 <= n:
    print(n, end = ' ')
    n = n - 1
else:
    print(f'\nwhile 종료 후: 변수 n => {n}')    

# %% 코딩 예제 03-10-todowhile.py
# 할 일 목록을 저장할 빈 리스트 생성
todo_list = []

while True:
    print("할 일 목록을 관리하는 프로그램입니다.")
    print("1. 할 일 추가")
    print("2. 할 일 목록 보기")
    print("3. 프로그램 종료")
    
    choice = input("선택할 옵션을 입력하세요 (1/2/3): ")
    
    if choice == '1':
        task = input("추가할 할 일을 입력하세요: ")
        todo_list.append(task)  # 할 일을 리스트에 추가
        print(f"'{task}'를 할 일 목록에 추가했습니다.")
    
    elif choice == '2':
        print("\n할 일 목록:")
        for task in todo_list:
            print(f"{task}")
    
    elif choice == '3':
        print("프로그램을 종료합니다.")
        break  # 반복문 종료
    
    else:
        print("올바른 옵션을 선택하세요.")
    
    print()  # 공백 줄을 추가하여 출력을 구분합니다.

# %% break
i = 1
while i <= 10:
    print(f'6 * {i} = {6*i}')
    if i == 3:
        break   
    i = i + 1

# %%
for s in 'python':
    if s in 'aeiou':
       continue
    print(s, end = ' ')
else:
 	print()

# %% 코딩 예제 03-11-menubreak.py
while True:
    user_input = int(input("1~10 사이 정수 입력(-1 입력시 종료) >> "))
    
    if user_input == -1:
        print("프로그램을 종료합니다.")
        break  # 반복문 종료
    
    if user_input < 1 or user_input > 10:
        print("1부터 10까지의 숫자를 입력하세요.")
        continue  # 현재 반복 중단 후 다음 반복 시작
    
    if user_input % 2 == 0:
        print(f"{user_input}는 짝수입니다.")
    else:
        continue  # 홀수일 경우 현재 반복 중단 후 다음 반복 시작

# %%
i = 7
for j in range(1, 10):
    print(f'{i} * {j} = {i*j} ', end=' ')

# %% 코딩 예제 03-12-multiplicationtable.py
for i in range(2, 10):
    for j in range(1, 10):
        print(f'{i} * {j} = {i*j:2d} ', end=' ')
    print()

# %% 본문 종료

##############################################################

# %% 연습 문제
def is_prime(number):
    if number < 2:
        return False
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False
    return True

n = int(input("정수를 입력하세요: "))
if n <= 1:
    print("2 이상의 정수를 입력하세요.")
else:
    print(f"2부터 {n}까지의 소수:")
    for num in range(2, n + 1):
        if is_prime(num):
            print(num, end=" ")

# %% 연습 문제
# 사용자로부터 숫자 입력 받기
numbers = input("여러 개의 숫자를 입력하세요 (숫자들을 공백으로 구분): ").split()

# 입력된 문자열을 숫자로 변환
numbers = [float(num) for num in numbers]

# 양수가 하나 이상 존재하는지 검사 (any() 함수 사용)
if any(num > 0 for num in numbers):
    print("양수가 하나 이상 존재합니다.")
else:
    print("모든 숫자가 양수가 아닙니다.")

# 모든 숫자가 양수인지 검사 (all() 함수 사용)
if all(num > 0 for num in numbers):
    print("모든 숫자가 양수입니다.")
else:
    print("최소한 하나의 숫자는 양수가 아닙니다.")

# %% 연습 문제
# 사용자로부터 단어들을 입력 받기 (공백으로 구분)
words = input("여러 개의 단어를 입력하세요 (단어들을 공백으로 구분): ").split()

# 모든 단어가 소문자인지 확인 (all() 함수 사용)
if all(word.islower() for word in words):
    print("모든 단어가 소문자로 구성되어 있습니다.")
else:
    print("적어도 하나의 단어는 대문자가 포함되어 있습니다.")

# %% 연습 문제
# 사용자로부터 숫자 입력 받기
numbers = input("여러 개의 숫자를 입력하세요 (숫자들을 공백으로 구분): ").split()

# 입력된 문자열을 숫자로 변환
numbers = [float(num) for num in numbers]

# 음수가 하나 이상 존재하는지 확인 (any() 함수 사용)
if any(num < 0 for num in numbers):
    print("음수가 하나 이상 존재합니다.")
else:
    print("모든 숫자가 양수 또는 0입니다.")

# %% 연습 문제