# ==========================
# ====== 학습내용 점검 ======
# ==========================

# %% checks learning contents

# %% 1
# 1-1
# def greet():
def greet(name):
    print(f'안녕, {name}!')

# 1-2
# def greet(name)
def greet(name):
    print(f'안녕, {name}!')

# 1-3
# def c_to_fahrenheit[celsius]:
def c_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit

# 1-4
# f_to_celsius(fahrenheit):
def f_to_celsius(fahrenheit):
    celsius = (fahrenheit - 32) * 5/9
    return celsius

# %% 2

# 2-1
def compute1(a, b):
    return a + b*2

print(compute1(3, 4))

# 2-2
def compute2(a, b):
    return a*2 + b/2

print(compute2(1+2, 4*2))

# 2-3
def convert1(a, b):
    return b + a

print(convert1('java', 'py'))

# 2-4
def convert2(a, b):
    return a*2 + b

print(convert2('py', 'java'))

# %% 람다 함수 정의와 호출

# 3-1
print((lambda: 3 * 4)())

# 3-2
print((lambda x, y: divmod(x, y))(10, 3))

# 3-3
dfun1 = lambda s: str.upper(s)
print(dfun1('python'))

# 3-4
dfun2 = lambda x, y: x**y
print(dfun2(3, 4))

# %% 4 if 문

# 4-1
# if (4 < 10)
if (4 < 10):
    print('4는 10보다 작다')

# 4-2
if ('p' <= 's'):
# print('s는 p보다 크다')    
    print('s는 p보다 크다')    

# 4-3
x = 10
# data = 'even' if x%2 == 0: else: 'odd'
data = 'even' if x%2 == 0 else 'odd'


# 4-4
a = 10
# if a == 10 print(f'{a}는 10이다.')
# else print(f'{a}는 10이 아니다.')

a = 10
if a == 10: print(f'{a}는 10이다.')
else: print(f'{a}는 10이 아니다.')

# %% 4-정답
 
# 4-1
if (4 < 10):
    print('4는 10보다 작다')

# 4-2
if ('p' <= 's'):
    print('s는 p보다 크다')    

# 4-3
x = 10
data = 'even' if x%2 == 0 else 'odd'

# 4-4
a = 10
if a == 10: print(f'{a}는 10이다.')
else: print(f'{a}는 10이 아니다.')

# %% 5 loop 문

# 5-1
for i in 10:
    print(i)

# 5-2
for i in 3.4:
    print(i)

# 5-3
for i in true, false:
    print(i)

# 5-4
n = 10
while 0 < n:
    n -= 1
print(n)

# %% 5-정답

# 5-1
for i in 10, 11:
    print(i)

# 5-2
for i in 3.4, 4.5:
    print(i)

# 5-3
for i in True, False:
    print(i)

# 5-4
n = 10
while 0 < n:
    n -= 1
    print(n)


# %% 6

# 6-1
for _ in range(1, 10, 3):
    print(_, end=' ')
print()

# 6-2
for _ in {2:2**3, 3:3**3, 4:4**3,}:
    print(_, end=' ')
print()

# 6-3
data = 0
while 10 > data:
    print(data, end=' ')
    if data == 5:
        break
    data += 1
print()

# 6-4
for _ in range(10):
    if _ % 3 == 1:
        continue
    print(_, end=' ')
print()

# %% 7
print(abs(-3.4), abs(-10))
print(max([10, 5, 12]), min(list(range(10, 0, -3))))
print(chr(ord('A')), ord(chr(97)))
print(any(['', '', 3]), all(list(range(3))))
print(list(range(1, 10, 4)), tuple(range(10, 14)))

# =============================
# ====== 도전! 프로그래밍 ======
# =============================

# %% Challenge Programming

# %% Q1
def fibonacci(n):
    fib_sequence = []
    a, b = 0, 1
    while a <= n:
        fib_sequence.append(a)
        a, b = b, a + b
    return fib_sequence

n = int(input("피보나치 수열을 어디까지 출력할까요? "))
if n < 0:
    print("음수를 입력하셨습니다. 양수를 입력해주세요.")
else:
    result = fibonacci(n)
    print(f"피보나치 수열(0부터 {n} 이하까지):\n{result}")

# %% 01-1
s = [0, 1]
s += [(s := [s[1], s[0] + s[1]]) and s[1] for k in range(10)]

print (s)
# %% Q2 check leap year
# Python program to check if year is a leap year or not

# function definition
def is_leap1(year):
    # divided by 100 means century year (ending with 00)
    # century year divided by 400 is leap year
    if (year % 400 == 0) and (year % 100 == 0):
        return True

    # not divided by 100 means not a century year
    # year divided by 4 is a leap year
    elif (year % 4 ==0) and (year % 100 != 0):
        return True
        # print("{0} is a leap year".format(year))

    # if not divided by both 400 (century year) and 4 (not century year)
    # year is not leap year
    else:
        return False
        # print("{0} is not a leap year".format(year))

# function definition
def is_leap(year):
    if (year % 4 == 0) and (year % 100 != 0) or (year % 400 == 0) :
        return True
    else:
        return False

# To get year (integer input) from the user
years = input("윤년을 검사할 년도 공백 구분으로 여러 개 입력 >> ").split()

for year in years:
    if is_leap(int(year)): s = f'{year}: 윤년'
    else: s = f'{year}: 윤년 아님'
    print(s)

# %% Q3
import math

# 변환할 도수 값 입력
degree_value = float(input("변환할 각도(degree) 값 입력 >> "))
dgree_to_radian = lambda degree_value: degree_value * (math.pi / 180)

# 결과 출력
print(f"{degree_value}도는 {dgree_to_radian(degree_value):.2f} 라디안입니다.")

# %% Q4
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

my_functions = [celsius_to_fahrenheit, kilometers_to_miles, pounds_to_kilograms]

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

    # 단위 변환 함수를 리스트에 저장
    result = my_functions[choice - 1](input_value)
    print(f"변환 결과: {result:.2f}")
else:
    print("올바른 번호를 선택하세요.")

# %% Q5
dates = int(input('한 달 최대 일수를 입력 >> '))
day = int(input('첫 날 1일의 시작 요일을 입력(0=일, 1=월, ... 6=토) >> '))
day %= 7 #7이 넘어가면 재설정

#요일 출력
print('\n', end= ' ')       
for i in '일월화수목금토':
    print(f'{i:s}', end= ' ')
    # print('%s' % i, end= ' ')
else: 
    print('\n')       

cnt = 0
#빈날짜 출력
if day != 0: 
    print('   ' * day, end = '')
    cnt += day

#1일부터 말일까지 출력
for i in range(1, dates + 1):
    print(f'{i:2d}', end= ' ')
    # print('%2d' % i, end= ' ')
    cnt += 1
    if cnt % 7 == 0: #일주가 모두 출력되면 다음부터는 다음 줄에서 출력
        print()
else: 
    print()

# %% Q6
import random as rd

# 당첨 번호
winnumber = sorted(rd.sample(range(1, 46), 6))

print(' 모의로또 당첨번호 '.center(28, '='))
print(winnumber)
print()

print(' 내 번호 확인 '.center(30, '-'))
mynumber = sorted(rd.sample(range(1, 46), 6))
cnt = 0
for i in mynumber:
    if i in winnumber:
        print(i, 'O ', end = ' ')
        cnt += 1
    else: 
        print(i, 'X ', end = ' ')

print()
print(cnt, '개 맞음')

# %% Q7
import random
answer = random.randint(1, 10)

indata = int(input('1에서 10사이의 수를 맞추세요 >> '))
while True:
    if indata == answer:
        print(f'축하합니다. {indata}: 정답입니다.')
        break
    elif indata < answer:   
        str = f'{indata}보다 더 큰 수로 다시 입력 >> '
    else:
        str = f'{indata}보다 더 작은 수로 다시 입력 >> '
    indata = int(input(str))

print(" 종료 ".center(30, '*'))

# %% Q8
def is_prime(number):
    if number < 2:
        return False
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False
    return True

n = int(input("정수를 입력하세요 >> "))

print()
if n <= 1:
    print("2 이상의 정수를 입력하세요.")
else:
    print(f"2부터 {n}까지의 소수:")
    for num in range(2, n + 1):
        if is_prime(num):
            print(num, end=" ")

# %% 종료
