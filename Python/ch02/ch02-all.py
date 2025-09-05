# %% 

# Ch02 자료형과 변수

## shift+Enter 실행: # %% 와 # %% 사이를 실행
## 선택한 후 shift+Enter 실행: 대화형 쉘로 실행

# %% 
## Section 01 파이썬 자료형과 리터럴 

# %% 자료형 개요
print(20, type(-7))
print(-3.67, type(-3.18))
print(0.34e1, 0.34E2)
print(64.6784e-1, 123.34E-2)
print(3 + 4j, type(5 - 4.3j))

# %% 문자열 str
print('Python is powerful.')
print("파이썬은 쉬워요.")
# print('파이썬은 강력해요.")
# print("파이썬은 확장성이 좋아요.')

print('''Beautiful is better than ugly.
Explicit is better than implicit.''')

print('"python"')
print("'java'")

print('py'[0], 'py'[1])

# %% bool
print(3 > 4, type(3 < 4))

print(bool(0), bool(0.0), bool(''))
print(bool(1), bool(0.1), bool('b'))

# %% 코딩 예제 02-01-datatypes.py 파이썬의 다양한 자료형
# 기본 자료형
print(10, type(10))
print(32.5234E2, type(3.14))
print(3-4j, type(4.5 + 8.5j))
print('python', type('456'))
print(True, type(False))

# 모임 또는 컨테이너 자료형
print([3, 4, 5], type(['str', True]))
print((2, 3, 4), type(([1, 2], 4.5)))
print({'MON':'월', 'TUE':'화'}, type({'AUG': 8, 'SEP': 9}))
print({1, 2, 3}, type({3.4, True}))

# %% literals & variable
print(True, False)
# 3000으로 인식하지 못하며 출력문 내부에서 출력 자료의 구분자 쉼표로 인식 
print(3,000) # 출력 자료 3과 0으로 인식 

# %% various radix literals
print(10, 0b10, 0B11) # 0b 0B 2진수
print(11, 0o11, 0O12) # 0o 0O 8진수
print(12, 0x12, 0X13) # 0x 0X 16진수
print(1_000, 1_000_000, 1_00) # 수에서 _

# %% comments
# 이후 줄 종료까지 주석
print('comments') # 이후 줄 종료까지 주석

''' 여러줄 주석에 활용
    수: int float complex
    문자열: str
    시퀀스형: list tuple
    매핍형: dict
    집합형: set frozenset
'''
# %% 코딩 예제 02-02-literals.py 다양한 리터럴과 진수 표현
# 리터럴
print('삼천', 3000, 3_000)
print('실수', 3.14, 314.1589e-2)

# 문자열 + 문자열 = 문자열 연결
# 숫자 0이 선행하는 다양한 진수 표현
print('2진수 ' + '1010은 10진수', 0b1010)
print('8진수 ' + '11은 10진수', 0o11)
print('16진수 ' + 'ff는 10진수', 0xff)

# %% 
## Section 02 변수와 모임 자료형

# %%
print('파이썬은 1990년에 개발되었다.')
print('자바는 1995년에 개발되었다.')

prog_lang = '파이썬은'
devp_year = 1990
print(prog_lang, devp_year, '년에 개발되었다.')

prog_lang = '자바는'
devp_year = 1995
print(prog_lang, devp_year, '년에 개발되었다.')

print(5 ** 2 * 3.14 * 4.5)

radius, height = 5, 4.5
pi = 3.14
print(radius * radius * pi * height)

radius, height = 2.3, 5.7
print(radius**2 * pi * height)

# %%
name = '홍길동'
직업 = '학생'
print(name, 직업)

# 2026_worldcup = '미국 캐나다 멕시코'
worldcup_2026 = '미국 캐나다 멕시코'
print('2026년 월드컵 개최국:', worldcup_2026)

# total@money = 300000
# name&person = 'tom'

# %%
help('keywords')

import keyword
print(keyword.kwlist)
print(len(keyword.kwlist))

# %% 코딩 예제 02-03-variables.py 식별자 명명 방식
# snake case naming
circle_radius = 7.83
cylinder_height = 2.61
ratio_of_circumference_to_diameter = 3.14
print('반지름', circle_radius, '원통 체적')
print(ratio_of_circumference_to_diameter * circle_radius ** 2 * cylinder_height )

# camel case naming
myUniversity = '한국대학교'
numberStudents = 20000
print(myUniversity, '학생 수', numberStudents)

# %% list tuple
lst = [10, 20, 30]
print(lst, type(lst))

lst = [1, 3.92, 3 > 4, 'list']
print(lst)
lst.append('py')
print(lst)

lst[0]
lst[4]

print(lst)
lst[1] = 'java'
print(lst)

# %% list tuple
tpl = (10, 20, 30)
print(tpl, type(tpl))

tpl = 1, 3.92, 3 > 4, 'tuple'
print(tpl, type(tpl))

tpl[0]
tpl[3]

# tpl[1] = 100
# tpl.append('py') # 오류발생

# %% 코딩 예제 02-04-listtuple.py 리스트와 튜플
shopping_list = ['T-셔츠', '바지', '정장']
shopping_list.append('구두')
print('쇼핑 목록', shopping_list)

weekend = '토요일', '일요일' # ('토요일', '일요일') 동일
print('주말', weekend)
day1, day2 = '토요일', '일요일' 
print('주말', day1, day2)

# %% dict
mart = {'라면':1200, '음료수':1500, '과자':800}
print(mart, type(mart))

mart['라면']
mart['음료수']

print(mart)
mart['과자'] = 900
print(mart)

print(mart)
mart['삼각김밥'] = 1700
print(mart)

mart.keys()
mart.values()

# mart[['아이스크림', '봉투']] = [700, 200]
# mart[True] = [700, 200]

# %% 코딩 예제 02-05-fruitdict.py 과일 영한 사전
vocabulary = {
    "apple": "사과", "banana": "바나나",
    "grape": "포도", "orange": "오렌지",
}
# 과일 추가
vocabulary['mango'] = '망고'
vocabulary['watermelon'] = '수박'

print("과일의 영한 사전입니다.")
print(vocabulary)

# %% set
basket = {'apple', 'orange', 'apple', 'pear'}
print(basket)

basket.add('banana')
print(basket)

# basket[0] # 오류 

myset = {1, 2, 3.4}
print(myset)
myset.add(True)
print(myset)

# myset.add([1, 2]) # 오류

# %% froseset
pl = frozenset({'python', 'kotlin'})
pl = frozenset(('python', 'kotlin'))
pl = frozenset(['python', 'kotlin'])
print(pl, type(pl))

# pl.add('java')  # 오류

# %% 코딩 예제 02-06-setfrozenset.py 색상을 처리하는 집합
# Set 예제, 중복된 "red"는 하나로 취급됨
colors_set = {"red", "blue", "green", "red"}  
print("Set:", colors_set)  # 출력: {"blue", "green", "red"}

colors_set.add("yellow")
print("Set after adding:", colors_set)  
colors_set.remove("green")
print("Set after removing:", colors_set)  

# Frozenset 예제
immutable_colors = frozenset(["red", "green", "blue"])
print("Frozenset:", immutable_colors)  

try:
    # 불변 객체이므로 추가할 수 없음
    immutable_colors.add("yellow")  
except AttributeError as e:
    # 출력: AttributeError: 'frozenset' object has no attribute 'add'
    print("AttributeError:", e)  

# %% mutbale vs immutable
help(id)

a = b = 1
print(id(a), id(b))
print(id(a) == id(b))

a = a + 1
print(id(a), id(b))
print(id(a) == id(b))

print(id(2), id(1+1), id(3-1))

lst = [1, 2, 3]
print(id(lst))

lst.append(4)
print(id(lst))

help(hash)

s, a, x, t = 'py', 10, 3.4, (1, 2, 3)
print(hash(s), hash(a))
print(hash(x), hash(t))

print(hash([1, 2, 3]))
print(hash({'one':1}))
print(hash({1, 2, 3}))

# %% 코딩 예제 02-07-mutablelist.py	가변성과 불변성 객체
# mutable object
os = ['unix', 'mac', 'windows']
print('id(os):', id(os))
os.append('linux')
print('id(os):', id(os))

# immutable object
py ='python'
print('id(py):', id(py))
py ='python' + ' language'
print('id(py):', id(py))

# %% 심화 학습
help(hash)

s, a, x, t = 'py', 10, 3.4, (1, 2, 3)
print(hash(s), hash(a))
print(hash(x), hash(t))

print(hash([1, 2, 3]))
print(hash({'one': 1}))
print(hash({1, 2, 3}))

# %% 
## Section 03 표준입력과 표준출력

# %% input()
input()
age = input('나이 입력 >> ')
print(age)

a = input('정수 입력 >> ')
print(a, type(a))
# print(a + 5) # 오류 발생

# %% int() float()
int('300')
float('3.61')

int('300.4')
float('3.61f')

int(3.56)
int(-3.4)
float(3.4)
float(3)

a = int(input('정수 입력 >> '))
print(a, type(a))
print(a + 5) 

x = float(input('실수 입력 >> '))
print(x, type(x))
print(a + x) 

# %% 코딩 예제 02-08-stdinput.py 표준 입력으로 면적 출력
# 표준 입력
width = float(input("실수로 가로 길이 입력 >> "))
height = int(input("정수로 세로 길이 입력 >> "))
print("가로:", width)
print("세로:", height)

# 계산 및 출력
area = height * width
print("삼각형의 넓이는", area/2, "입니다.")
print("사각형의 넓이는", area, "입니다.")

# %% string format mathod
print('개발환경 {}와 {}'.format('colab', 'codespace'))
print('개발환경 {}와 {}'.format('colab'))
print('개발환경 {0}와 {1}'.format('colab', 'codespace'))
print('개발환경 {1}와 {0}'.format('colab', 'codespace'))
print('개발환경 {ide1}와 {ide2}'.format(ide1='colab', ide2='codespace'))

# %% format string
s = f'2026년 월드컵'
print(s)

print(f'{3 * 3 * 3.14}')
print(f'{3 ** 4}')
print(f'{12 // 4}')
print(f'{1.1 + 3.1}')
print(f'{0b11 + 0xa}')

year = 2026
nation = 'North America'
print(F'{year} 월드컵 개최국: {nation}')

width, height = 3, 6
print(f'가로: {width}, 세로: {height}, 사각형 면적: {width*height}')
print(f'가로: {width}, 세로: {height}, 삼각형 면적: {width*height / 2}')

# %% 코딩 예제 02-09-outformat.py	메소드 str.format()와 f'str' 활용
# 변수에 가로와 세로 길이 저장
width, height = 3, 6
# str.format()
print('가로: {}, 세로: {}, 사각형 면적: {}'.format(width, height, width*height))

# 정수로 인자 지정
print('가로: {0}, 세로: {1}, 사각형 면적: {2}'.format(width, height, width*height))
# 키워드 area로 면적 인자 지정
print('가로: {}, 세로: {}, 사각형 면적: {area}'.format(width, height, area=width*height))

# format string
pi, radius = 3.14, 5.78
print(f'반지름: {radius}, 원면적: {radius*radius*pi}')
print(f'반지름: {radius}, 원둘레: {2*pi*radius}')

# %% str % 
name = '영철'
print('안녕, %s!' % name)

width, height = 5, 7.3
area = width * height
print('가로 %d, 세로 %f: 사각형 면적 %f' % (width, height, area))
print('가로 %d, 세로 %f: 삼각형 면적 %f' % (width, height, area/2))

width, height = 17, 32.32872
print('가로 %5d, 세로 %10.2f: 삼각형 면적 %.3f' % (width, height, width * height / 2))

# %% format dict 
st = {'name':'김현수', 'age':20, 'dept':'인공지능학과'}
'이름: {} 나이: {} 학과: {}'.format(st['name'], st['age'], st['dept'])
'이름: {0} 나이: {1} 학과: {2}'.format(st['name'], st['age'], st['dept'])

st = {'name':'이희소', 'age':19, 'dept':'빅데이터학과'}
'이름: {name} 나이: {age} 학과: {dept}'.format(name=st['name'], age=st['age'], dept=st['dept'])
'이름: {name} 나이: {age} 학과: {dept}'.format(**st)
'이름: {name} 학과: {dept}'.format(**st)
'나이: {age} 학과: {dept}'.format(**st)

# %% format dict 
# 3.11 이하에서는 동일 따옴표 사용 불가능
na = {'nation':'대한민국', 'capital':'서울'}
f'국가: {na["nation"]} 수도: {na["capital"]}'
f"국가: {na['nation']} 수도: {na['capital']}"

# 3.12 이상에서는 동일 따옴표 사용 가능
f'국가: {na['nation']} 수도: {na['capital']}'
f"국가: {na["nation"]} 수도: {na["capital"]}"

# %% format specifiers
won, ex_rate = 150000, 1228.4 
'{} 원은 $ {}'.format(won, won/ex_rate)
'{:d} 원은 $ {:10f}'.format(won, won/ex_rate)
'{:10d} 원은 $ {:.2f}'.format(won, won/ex_rate)

won, ex_rate = 150000, 1478.2 
f'{won} 원은 {chr(8364)} {won/ex_rate}'
f'{won:d} 원은 {chr(8364)} {won/ex_rate :10f}'
f'{won:10d} 원은 {chr(8364)} {won/ex_rate :.2f}'

# %% format specifiers
a = 11
'10진수: {} 2진수: {:b} 8진수: {:o} 16진수: {:x}'.format(a, a, a, a)
'10진수: {0} 2진수: {:b} 8진수: {:o} 16진수: {:x}'.format(a, a, a, a)

a = 16
'10진수: {0} 2진수: {0:05b} 8진수: {0:05o} 16진수: {0:05x}'.format(a)
'10진수: {0} 2진수: {0:5b} 8진수: {0:5o} 16진수: {0:5x}'.format(a)

a = 16
f'10진수: {a} 2진수: {a:05b} 8진수: {a:05o} 16진수: {a:05x}'

# %% module math
import math

dir(math)

print(math.pow(3, 4))
print(math.fsum([3.3, 4.4]))
print(math.sqrt(16))

print(math.pi)
print(math.e)

# %% 코딩 예제 02-10-circle.py	모듈 math로 원의 정보 입력과 출력
# 원주율 pi를 사용하기 위해 모듈 math 불러오기
import math

# 모듈 math의 원주율 pi와 자연수(오일러수) e 출력
print('math.pi:{:.4f} math.e:{:.4f}'.format(math.pi, math.e))

# 표준 입력을 실수로 변환해 저장
radius = float(input("원의 반지름을 입력하세요: "))

# 연산과 출력
area = math.pi * radius ** 2
print(f"원의 둘레는 {2*math.pi*radius : 10.2f} 입니다.")
print(f"원의 넓이는 {area: 10.2f} 입니다." )

# %% 심화 학습
x = 3.141592
print('1234567890abcdef' * 2)
print(f'{x:16e}{x:16E}')
print(f'{x*100:16e}{x*100:16E}')
print(f'{x*10**3:16g}{x*10**21:16g}')
print(f'{x*10**3:16G}{x*10**21:16G}')

# %%
print('12345' * 3)
print(f'{0x41:5c}{65:5c}{0o101:5c}')
print(f'{0x42:<5c}{67:^5c}{0o104:>5c}')

# %%
x = .123
print(f'{x:8.1%} {x:.2%} {x:f}')

# %%
p1 = 'java'
p2 = 'python'
p3 = 'kotlin'
print('1234567890' * 3)
print(f'{p1:10s}{p2:10s}{p3:10s}')
print(f'{p1:<10s}{p1:^10s}{p1:>10s}')
print(f'{p2:<10s}{p2:^10s}{p2:>10s}')

# %% 본문 종료