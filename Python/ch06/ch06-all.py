# %% 단원 06

# %% 1절 함수 정의와 활용

# %%
dir(__builtins__)
help(eval)

eval('3.14 * 4.78**2')

# %% 추가 학습
help(exec)
exec('3.14 * 4.78**2') # 출력이 안됨
exec('print(3.14 * 4.78**2)')
exec('print(eval("3.14 * 4.78**2"))')

# %% 실행 순서
def print_message():
    print("함수 내에서 메시지 출력")

print("함수 호출 전")
print_message()
print("함수 호출 후")

# %% 코딩 예제 06-01funcbasic.py
# 함수 정의
def greet(name):
    print(f"안녕하세요, {name}!")

print("함수 호출 전")
# 함수 호출
greet("Alice")
greet("Bob")
print("함수 호출 후")

# %%
# add라는 이름의 함수를 정의
def add(x, y): # x와 y라는 매개변수
    return x + y # x와 y의 합을 반환

add(3, 5)

f = add

f(3, 5)

id(add)
id(f)

f, add
add is f

hash(add), hash(f)

# %% 지역 변수와 전역 변수
## 지역 변수와 전역 변수의 예시
def func():
    b = 2 # 지역 변수 b에 2를 할당
    print(b) # 지역 변수 b의 값을 출력, 결과: 2

print(b) # 지역 변수 b의 값을 출력, 오류: NameError: name 'b' is not defined 

# %%
def func():
    b = 2 # 지역 변수 b에 2를 할당
    print(a) # 전역 변수 a의 값을 출력, 결과: 1
    print(b) # 지역 변수 b의 값을 출력, 결과: 2

a = 1 # 전역 변수 a에 1을 할당
func() # func 함수를 호출합니다.

print(a) # 전역 변수 a의 값을 출력, 결과: 1
print(b) # 지역 변수 b의 값을 출력, 오류: NameError: name 'b' is not defined 

# %% 내장 함수 locals()
def double(x): # double이라는 이름의 함수를 정의합니다. x라는 매개변수를 받습니다.
    a = 2
    print(locals())
    return x * a # x의 두 배를 반환합니다.

b = 10
double(b)

# %% 내장 함수 globals()
def double(x): # double이라는 이름의 함수를 정의, x라는 매개변수를 받음
    a = 2
    return x * a # x의 두 배를 반환합니다.

b = 10
double(b)
print(globals())

globals()['b']

# %% 코딩 예제 06-02localvar.py
def addone():
    '''함수에서 대입에 사용되는 변수는 지역변수'''
    i = 30 # 지역 변수 생성
    i += 1 # 지역 변수 수정
    print(f'\t지역 변수 i: {i}') # 지역 변수 참조

i = 20 # 전역 변수, 이름 i가 위의 지엽 변수와 같으나 다른 변수
print(f'전역 변수 i: {i}') # 전역 변수 i 출력
addone() # 함수 호출
print(f'전역 변수 i: {i}') # 전역 변수 i 출력

# %% 코딩 예제 test
def addone():
    '''함수에서 대입에 사용되는 변수는 지역변수'''
    i = 30 # 지역 변수 생성
    i += 1 # 지역 변수 수정
    print(f'\t지역 변수 i: {i}') # 지역 변수 참조
    print(globals())
    print(locals())
    print(vars())

i = 20 # 전역 변수, 이름 i가 위의 지엽 변수와 같으나 다른 변수
print(f'전역 변수 i: {i}') # 전역 변수 i 출력
addone() # 함수 호출
print(f'전역 변수 i: {i}') # 전역 변수 i 출력

# %% 코딩 예제 06-03globalvar.py
def addone():
    '''대입이 없는 변수가 참조되면 전역변수로 인식'''
    print('\t전역 변수 i 읽기, i + 1: ', i + 1) 

i = 20 #전역변수
print('i = ', i)
addone() #함수 호출
print('i = ', i)

# %%
# 다음은 쉘을 새로 시작해 실행
def addone():
    # 대입이 없는 변수가 참조되면 전역변수로 인식
    # 그러나 전역변수에 i가 없다면 오류 발생
    print('\t전역 변수 i 읽기, i + 1: ', i + 1) 
    
addone() #함수 호출

# %%
value += 1

# %%
def addone():
    '''대입이 있는 변수는 지역 변수로 인식'''
    # 호출되면 오류 메시지 출력
    print('\t지역 변수 i 읽기, i + 1: ', i + 1) 
    i += 1 # 수정이 있으므로 i는 지역 변수로 인지
    
i = 20 # 전역 변수
print('i = ', i)
addone() # 함수 호출로 함수 내부에서 오류
print('i = ', i)

# %% 코딩 예제 06-04keywordglobal.py 키워드 global
def addone():
    '''명시적으로 변수를 전역변수로 지정'''
    global i # i를 명시적으로 전역 변수로 인식
    print(f'\t함수 addone() 내부, 전역 변수 i 읽기: i + 1: {i + 1}') 
    i += 1 # 전역 변수 i 수정
    
i = 20 # 전역 변수
print(f'함수 addone() 호출 이전: i = {i}')
addone() 
print(f'함수 addone() 호출 이후: i = {i}')

# %%
# greet라는 이름의 함수를 정의, 매개변수: name과 message
def greet(name, message): 
    print(name, message) # name과 message를 출력

greet("영철", "안녕!") 
greet("희수", "잘 있지~~~") 

greet("민수")

# %%
# greet 함수 매개변수: name, message
# message 매개변수에는 "Hello"라는 기본값을 지정
def greet(name, message="안녕!"): 
    print(name, message) # name과 message를 출력

def greet(message="안녕!", name): 
    print(name, message) # name과 message를 출력

greet("가희") # message 인자는 생략, 기본 값인 '안녕!'으로 출력
greet("명빈", "Hi") 

# %%
def default_arg(a, obj=[]):
    obj.append(a)
    return obj

default_arg(1)
default_arg(2)
default_arg(3)

# %%
def default_none(a, obj=None):
    if obj is None:
        obj = []
    obj.append(a)
    return obj

default_none(1)
default_none(2)
default_none(3)
default_none(3, [10, 20])

# %%
def getprime():
    return 2, 3, 5, 7

a, b, c, d = getprime()
a, b, c, d
a, b, c, = getprime()
prime = getprime()
prime
prime[0], prime[1]

# %%
def empty(): 

# %%
# 빈 함수 정의
def empty(): 
    pass # pass 키워드를 사용하여 빈 함수로 정의

result = empty() # func 함수를 호출하고, 결과값을 result라는 변수에 저장
print(result) # result의 값을 출력 결과: None

def emptyfunc(): 
    return

result = emptyfunc() 
print(result) # result의 값을 출력 결과: None

# %%
if not empty():
    print('빈 함수')

if not emptyfunc():
    print('빈 함수')

# %%
def my_apply(func, x, y): 
    return func(x, y) 

def my_add(a, b):
    return a + b

def my_mult(a, b):
    return a * b

my_apply(my_add, 3, 5) 
my_apply(my_mult, 3, 5) 

my_apply(lambda a, b: a - b, 10, 5) 
my_apply(lambda a, b: a * b, 10, 5) 

# %%
def inc(n):
    def add(x):
        return x + n
    return add

incbase100 = inc(100)
incbase100(10)

def my_inc(n):
    return lambda x: x + n

incbase50 = my_inc(50)
incbase50(20)

# %%%
def mult(x, y, z): 
    return x * y * z

mult(3, 4, 5)

dir()
dir(__builtins__)
dir(mult)

# %%
def calc(x, y, z): 
    return x + y - z

calc(3, 4, 2)

vars()
globals()

vars()['calc']
globals()['calc']

id(calc)
hex(id(calc)).upper()

vars()['calc'](5, 8, 3)
globals()['calc'](5, 8, 3)

# %% 추가 학습 
def my_test(x, y):
    print(vars()) 
    return x + y

my_test(3, 4)

# %%
# 함수 add() 구현, docstring 예시
def add(x, y):
    """두 수의 합을 반환하는 함수입니다.

    매개변수:
        x (int): 첫 번째 숫자입니다.
        y (int): 두 번째 숫자입니다.

    반환값:
        int: x와 y의 합입니다.

    예외:
        TypeError: x나 y가 정수가 아닌 경우 발생합니다.

    예제:
        >>> add(3, 5)
        8
    """
    if not isinstance(x, int) or not isinstance(y, int):
        raise TypeError("x와 y는 정수여야 합니다.")
    return x + y

help(add) # add 함수에 대한 도움말을 출력
print(add.__doc__)

# %% 코딩 예제 06-05converttemperature.py
# 온도 변환 함수
def celsius_to_fahrenheit(celsius):
    """섭씨 온도를 화씨 온도로 변환하는 함수입니다.

    매개변수:
        celsius (float): 섭씨 온도입니다.

    반환값:
        float: 화씨 온도입니다.

    예제:
        >>> celsius_to_fahrenheit(0)
        32.0
    """
    return celsius * 1.8 + 32 # 섭씨 온도에 1.8을 곱하고 32를 더하여 화씨 온도를 반환합니다.

def fahrenheit_to_celsius(fahrenheit):
    """화씨 온도를 섭씨 온도로 변환하는 함수입니다.

    매개변수:
        ...
        fahrenheit (float): 화씨 온도입니다.

    반환값:
        float: 섭씨 온도입니다.

    예제:
        >>> fahrenheit_to_celsius(32)
        0.0
    """
    return (fahrenheit - 32) / 1.8 # 화씨 온도에서 32를 빼고 1.8로 나누어 섭씨 온도를 반환합니다.

def convert_temperature(temp, unit="C"):
    """온도와 단위를 받아서 다른 단위로 변환하는 함수입니다.

    매개변수:
        temp (float): 온도입니다.
        unit (str): 단위입니다. "C" 또는 "F" 중 하나여야 합니다. 기본값은 "C"입니다.

    반환값:
        tuple: 변환된 온도와 단위를 튜플로 반환합니다.

    예외:
        "C" 또는 "F" 가 아니면: 'unit이 "C" 또는 "F"가 아닌 경우 발생합니다.'를 반환합니다.

    예제:
        >>> convert_temperature(0)
        (32.0, 'F')
        >>> convert_temperature(32, 'F')
        (0.0, 'C')
    """
    if unit == "C": # unit이 "C"인 경우
        return celsius_to_fahrenheit(temp), "F" 
    elif unit == "F": # unit이 "F"인 경우
        return fahrenheit_to_celsius(temp), "C" 
    else: # unit이 "C"나 "F"가 아닌 경우
        return "unit은 'C' 또는 'F'여야 합니다." 

# 섭씨 0도를 화씨로 변환합니다. 결과: (32.0, 'F')
print(convert_temperature(0)) 
# 화씨 32도를 섭씨로 변환합니다. 결과: (0.0, 'C')
print(convert_temperature(32, 'F')) 
# 켈빈 100도를 변환하려고 합니다. 결과: "unit은 'C' 또는 'F'여야 합니다."
print(convert_temperature(100, 'K'))

# %% 2절 위치 인자와 키워드 인자

# %%
def compute(item, price):
    print(f'품목: {item}, 단가: {price}원')

compute('banana', 1000)

compute(item='포도', price=2000)
compute(price=3000, item='배')

def compute(item, price):
    print(f'품목: {item}, 단가: {price}원')

compute('귤', price=500)
compute(item='귤', 500)
compute('사과', item='귤')

# %% 코딩 예제 06-06namedargument.py
def greet(name, greeting, farewell):
    return f"{greeting}, {name}! {farewell}!"

# 위치 인자 사용
result = greet("Aice", "안녕", "잘 지내~~~")
print(result)  

# 키워드 인자 사용
result = greet(name="Bob", greeting="안녕", farewell="잘 가")
print(result)  

# 혼합 사용
result = greet("Charlie", greeting="안녕", farewell="잘 가")
print(result)  # 출력: "안녕, Charlie! 잘 가!"

# %%
print(1, 2, 3)
print('python', 3.15)

print(1, 2)
print(1, 2, 3, sep = ', ')
print(1, 2, 3, sep = '--', end = ' 출력종료\n')

# %% 
def sum_numbers(*args):
    result = 0
    for num in args:
        result += num
    return result

# 가변 인자 사용
total = sum_numbers(1, 2, 3, 4, 5)
print("합계:", total)  # 출력: "합계: 15"

sum_numbers([10, 20, 30])
sum_numbers(*[10, 20, 30])

lst = [3, 4, 5]
sum_numbers(*[10, 20, 30], *lst)
sum_numbers(10, 20, 30, *[3, 4, 5])

# %%
# personal_info라는 이름의 함수를 정의
# **kwargs라는 사전 형식 키워드 인자
def personal_info(**kwargs): 
    for kw, arg in kwargs.items(): # kwargs 딕셔너리를 순회하며
        print(kw, ': ', arg, sep='') # 각 키와 값 쌍을 출력합니다.

personal_info(name='홍길동', age=30, address='서울시 용산구 이촌동') 

info = dict(phone='010-1234-5678', email='hong@naver.com')
personal_info(**info) 

info = dict(phone='010-1234-5678', email='hong@naver.com')
personal_info(**info, **dict(name='김한길', age=30)) 

info = dict(phone='010-3017-5678', email='hang@naver.com')
personal_info(**info, name='김한수', age=40) 


# %%
# 함수 정의: 일반 인자와 *args를 함께 사용
def display_info(name, *args):
    print("이름:", name)
    print("추가 정보:")
    for info in args:
        print(info)

# 함수 호출: 일반 인자와 다수의 추가 정보 전달
display_info("Alice", "나이: 30세", "도시: 뉴욕", "직업: 개발자")

# 함수 정의: 일반 인자와 *args를 함께 사용
def display_info(name, *args):
    print("이름:", name)
    print("추가 정보:", ", ".join(args))

# 함수 호출: 일반 인자와 다수의 추가 정보 전달
display_info("강미빈", "나이: 21세", "도시: 서울", "직업: 모델")

# %% 코딩 예제 06-07argskwargs.py
# 주문 정보를 저장하는 사전
orders = []

# 함수를 사용하여 주문을 추가하는 기능
def add_order(item, *options, **special_requests):
    global orders
    order = {"item": item, "options": options, "special_requests": special_requests}
    orders.append(order)

# 함수를 사용하여 주문 목록을 출력하는 기능
def display_orders():
    global orders
    for i, order in enumerate(orders, 1):
        print(f"주문 {i}:")
        print(f"항목: {order['item']}")
        if order['options']:
            print("옵션:", ", ".join(order['options']))
        if order['special_requests']:
            print("특별 요청:")
            for key, value in order['special_requests'].items():
                print(f"- {key}: {value}")
        print("\n")

# 주문 추가
add_order("피자", "치즈", "페퍼로니", 소스="바베큐", 요구사항="양파 빼고")
add_order("스테이크", "미디웰", 소스="마늘버터", 추가사이드="감자튀김")
add_order("샐러드", "시저", 추가재료="치킨")

# 주문 목록 출력
print("주문 목록:")
display_orders()

# %% 3절

# %% argument tuple unpacking
def f(x, y, z):
    print(f'x = {x}, y = {y}, z = {z}')

f(*(1, 2, 3))
f(*(1, 2, 3, 4))

f(1, 2, 3)

f(*[1, 2, 3])
f(*{1, 2, 3})
f(*'abc')

# %%
fruits = ["사과", "바나나", "딸기"]
print(fruits)

print(*fruits)
print(*fruits, sep= ' # ')

# %%
lst1= [1, 2]
lst2= [3, 4]
lst3= [5, 6]

merged = lst1 + lst2 + lst3
merged

my_merged = [*lst1, *lst2, *lst3]
my_merged

# %%
s1 = list("Python")
s1

s2 = [*"Python"]
s2

s3 = [*'밤낮']
s3

# %%
lst = [1, 2, 3, 4, 5, 6]
a, *b, c = lst
a, b, c
b

*a, b = 10, 20, 30, 40
a
b

*a, = 10, 20, 30, 40
a

*a = 10, 20, 30, 40 # starred assignment target must be in a list or tuple

# %%
p1 = "Python"
p1

*p2, = "Python"
p2

a, *p3 = "Python"
a
p3

*p4 = "Python" # starred assignment target must be in a list or tuple

# %%
x = [1, 2, 3]
y = [4, 5, 6]
z = zip(x, y)
z

lst = list(z)
lst

x2, y2 = zip(*lst)
x2
y2

x == list(x2) and y == list(y2)

# %%
x = [1, 2, 3]
y = [4, 5, 6]
a, b, c = zip(x, y)
a
b
c

a, *b = zip(x, y)
a
b

*a, = zip(x, y)
a

# %%
x = [1, 2, 3]
y = [4, 5, 6]
x2, y2 = zip(*zip(x, y))
x2
y2

x == list(x2) and y == list(y2)

# %% 추가 test
test = ((1, 4), (2, 5), (3, 6))
x, y = zip(*test)
x
y

# %% 코딩 예제 06-08unpacking.py
# 상품 목록과 각 상품의 가격을 입력 받음
def get_purchase():
    products = input("구매한 상품 목록 (콤마로 구분): ").split(',')
    prices = input("각 상품의 가격 (콤마로 구분): ").split(',')
    return products, prices

# 여러 정수 형태 문자열을 변환해 정수의 목록을 반환
def convert_int(*args):
    lst=[]
    for i in args:
        lst.append(int(i))
    return lst

# 총 금액 계산
def calculate_total(products, *prices):
    total = sum(prices)
    return total

# 사용자로부터 상품 목록과 가격을 입력받음
products, prices = get_purchase()

# 입력된 가격을 정수로 변환하고 언패킹하여 총 금액 계산
prices = convert_int(*prices)

# 다음 한 줄의 컴프리헨션으로도 가능 
# prices = [int(price) for price in prices]

total_price = calculate_total(*prices)

# 결과 출력
print("\n상품 목록:", products)
print("가격 목록:", prices)
print("총 금액:", total_price, "원")

# %%
def f(java, python):
    print(f'java = {java}, y = {python}')

f(1995, 1991)
f(java=1995, python=1991)

f(**{'java': 1995, 'python': 1991})

f(**{'C': 1971, 'C#': 2002}) # 오류, 인자의 이름이 다름

# %%
dict1 = {"밤": 1000, "배": 3000}
dict2 = {"감": 1200, "귤": 500}
merged = dict1
merged.update(dict2)
merged

merged_dict = {**dict1, **dict2}
merged_dict

# %%
dict1 = {"A": 65, "B": 66}
dict2 = {"C": 67, "D": 68}
dlst1 = list(dict1.items())
dlst1
dlst2 = list(dict2.items())
dlst2

my_merged_dict = dict((*dlst1, *dlst2))
my_merged_dict

final_merged_dict = dict((*list(dict1.items()), *(list(dict2.items()))))
final_merged_dict

# %% 코딩 예제 06-09namedarg.py
# 사전 압축 풀기 연산자 **a를 파이썬 내장 함수에 활용하는 예시
# **kwargs라는 사전 형식 키워드 인자
def print_info(**kwargs): 
    for kw, arg in kwargs.items(): # kwargs 딕셔너리를 순회하며
        print(kw, ': ', arg, sep='') # 각 키와 값 쌍을 출력

info = {"name": "Alice", "age": 20, "hobby": "reading"} 
print_info(**info) 

# add라는 이름의 함수를 정의
def add(x, y): # x와 y라는 매개변수
    return x + y # x와 y의 합을 반환

# numbers라는 이름의 딕셔너리를 정의
# 키와 값의 쌍으로 x와 y를 저장, 반드시 키는 x, y로 해야 함
numbers = {"x": 10, "y": 20} 
# add 함수를 호출하고, numbers 딕셔너리를 **로 언패킹하여 키워드 인자로 전달
result = add(**numbers) 
print(result) 

# %%
def pos_kwd_function(pos1, pos2, /, arg, *, kwd1, kwd2):
    print(f'위치 인자: pos1 = {pos2}, pos2 = {pos2}')
    print(f'일반 인자: arg = {arg}')
    print(f'키워드 인자: kwd1 = {kwd1}, kwd2 = {kwd2}')

pos_kwd_function(1, 2, 3.4, kwd1='java', kwd2='kotlin')
pos_kwd_function(1, 2, arg=3.4, kwd1=10, kwd2=7.9)

pos_kwd_function(1, pos2=2, 3.4, kwd1='java', kwd2='kotlin')
pos_kwd_function(1, 2, arg=3.4, 10, kwd2=7.9)

# %%
def pos_only_arg(arg, /):
    print(arg)

pos_only_arg(100)
pos_only_arg(arg=100)

def pos_kwd_function1(/, pos1, pos2, arg, *, kwd1, kwd2):
    pass

# %%
def kwd_only_arg(*, arg):
    print(arg)

kwd_only_arg(arg=100)    
kwd_only_arg(100)    
    
def pos_kwd_function1(pos1, pos2, /, arg, kwd1, kwd2, *):
    pass

# %%
sum([1, 2])
sum([1, 2], start=5)
sum([1, 2], 10)

sum(iterable=[1, 2])

# %%
pl = ['c', 'python', 'java', 'go']

sorted(pl)
sorted(pl, reverse=True)

sorted(pl, key=len)
sorted(pl, key=len, reverse=True)

sorted(pl, len, True)

# %%
def fun(n, **kwds, *, kwd):

def fun1(name, **kwds):
    return 'name' in kwds

fun1(30000, **{'name': '미수', 'age': 35})
fun1(20000, **{'job': '학생', 'age': 25})

def fun2(name, /, **kwds):
    return 'name' in kwds

fun2(30000, **{'name': '미희', 'age': 21})

# %% 코딩 예제 06-10orderpizza.py
# 피자 주문 함수 정의
def order_pizza(size, sauce, /, *toppings):
    print(f"\n{size} 크기의 피자 주문이 완료되었습니다.")
    print("토핑: ", end="")
    for topping in toppings:
        print(topping, end=", ")
    print(f"\n소스: {sauce}\n")

# 사용자로부터 주문 정보 입력 받음
print("피자 주문을 시작합니다.")
size = input("피자 크기 (소, 중, 대): ")

# 피자 토핑 입력
print("토핑을 입력하세요 (콤마로 구분): ")
topping_input = input()
toppings = topping_input.split(',')

# 소스 선택th
sauce = input("소스 선택 (토마토, 바베큐, 크림): ")
# 피자 주문 함수 호출
order_pizza(size, sauce, *toppings)

# %% 종료

# %% 참고 내용

# %% closure
def a():
    b = 1
    def c():
        nonlocal b
        print(b)
    return c

inner_func = a()

import types
cell = types.CellType(42)
exec(inner_func.__code__, closure=(cell,))

# %%
def display_info(name, age, city):
    print(f"이름: {name}")
    print(f"나이: {age}")
    print(f"도시: {city}")

person_info = {"name": "Bob", "age": 25, "city": "로스앤젤레스"}
# ** 연산자를 사용하여 사전 언패킹
display_info(**person_info)

# %%
my_first_dict = {"A": 1, "B": 2}
my_second_dict = {"C": 3, "D": 4}

my_merged_dict = {**my_first_dict, **my_second_dict}
my_merged_dict
