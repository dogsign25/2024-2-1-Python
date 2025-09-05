# ==========================
# ====== 학습내용 점검 ======
# ==========================

# %% Checks Learning Contents

# %% 1. 
def compute1(x = 10, y = 1, z = 2):
    return x - y - z

compute1()
compute1(20)
compute1(30, 10)
compute1(30, 20, 10)

def compute2(item, price=100, qty=1):
    print(f'{item} {price} {qty}')

compute2('banana')
compute2('오렌지', 1000)
compute2('포도', 2000, 2)
compute2(price=3000, item='멜론', qty=5)

# %% 2
def fun1(arg1=1, arg2):
    pass

def fun2(**kwargs, pos):
    pass

def fun3(**kwargs, *args):
    pass

def fun4(arg1, arg2=1, arg3):
    pass

# %% 3

# 3-1
def test1():
    print('\t', a + 1)

a = 1
test1()
print(a)

# 3-2
def test2():
    b = 11
    print('\t', b + 1)

b = 1
test2()
print(b)

# 3-3
def test3():
    global c
    c = 10
    print('\t', c + 1)

c = 1
test3()
print(c)

# 3-4
def test4():
    d = 10
    e = d + 10
    print('\t', e)

e = 1
test4()
print(e)

# %% 4

# 4-1
def f1(arg=[]):
    arg.append(1)
    return arg

print(f1())
print(f1())

# 4-2
def f2(arg=None):
    if arg==None: arg=[]
    arg.append(1)
    return arg

print(f2())
print(f2())

# 4-3
def f3():
    return max

print(f3()(1, 2, 3))

# 4-4
def f4():
    return min

print(f4()(1, 2, 3))

# %% 5

# 5-1
def argtest(*nums):
    s = 1
    for num in nums:
        s += num
    return s

print(argtest(1, 2, 3))
print(argtest(*[1, 2, 3, 4]))    

# 5-2
def kwtest(**kwargs):
    a = 1
    for key in kwargs:
        if key in ['java', 'python']:
            a += kwargs[key]
    return a

print(kwtest(java=10, python=12, kotlin=36, c=8))
print(kwtest(**{'java':10, 'C++':7, 'python':5}))    

# %% 6
*a, = 1, 2, 3, 4
print(a)

*a, b = 1, 2, 3, 4
print(a)

a, *b = 1, 2, 3, 4
print(a)

a = [*[1, 2], *[3, 4]]
print(a)

d = dict(([1, 2], [3, 4]))
print({**d})

a, b = (zip(*zip([1, 2], [3, 4])))
print(a)

# %% 7
def arg_func(a, /, b, *, c):
    print(f'{a} {b} {c}')

arg_func(1, 2, c=3)
arg_func(2, 2, c=3)
arg_func(1, b=3, c=5)
arg_func(2, c=3, b=5)

# %% 8
def named_func(a, /, b, *, c):
    print(f'{a} {b} {c}')

named_func(1, /, b)
named_func(1, 2, 3)
named_func(1, 2, b=3)
named_func(1, *, b)

# =============================
# ====== 도전! 프로그래밍 ======
# =============================

# %% Challenge Programming

# %% cp1
# 덧셈 함수
def add(x, y):
    return x + y

# 뺄셈 함수
def subtract(x, y):
    return x - y

# 곱셈 함수
def multiply(x, y):
    return x * y

# 나눗셈 함수
def divide(x, y):
    if y != 0:
        return x / y
    else:
        return "나눌 수 없음"

operation = {'+':add, '-':subtract, '*':multiply, '/':divide}

op = input('수행할 연산 기호(+, -, *, / 중 하나)를 입력 >> ')
a = input('공백을 구분으로 두 수를 입력 >> ').split()
# x, y = int(a[0]), int(a[1])
x, y= list(map(int, a))

# 결과 출력
if op in operation:
    print(f"연산 결과: {x} {op} {y} = {operation[op](x, y)}")
else:
    print(f'연산자가 잘못 입력되었습니다.')

# %% cp2
def transpose_matrix(matrix):
    # 이차원 리스트의 행과 열의 길이를 구함
    num_rows = len(matrix)
    num_cols = len(matrix[0])

    # 전치행렬을 초기화
    transposed = []
    for i in range(num_cols):
        transposed_row = []
        for j in range(num_rows):
            transposed_row.append(matrix[j][i])
        transposed.append(transposed_row)

    return transposed

# 테스트용 이차원 리스트
original_matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

# 전치행렬을 구하고 출력
transposed_matrix = transpose_matrix(original_matrix)
for row in transposed_matrix:
    print(row)

# %% cp3 피보나츠 수열
def fibonacci_sequence(n):
    fib_sequence = [0, 1]  # 초기 두 개의 피보나치 수
    while len(fib_sequence) < n:
        next_fib = fib_sequence[-1] + fib_sequence[-2]
        fib_sequence.append(next_fib)
    return fib_sequence

# n까지의 피보나치 수열을 출력
n = int(input("피보나치 수열(0, 1, ...) n 개 출력, 2 이상 정수 입력 >> "))
# n = 3
if n < 2:
    print("n은 2 이상이어야 합니다.")
else:
    result = fibonacci_sequence(n)
    print(f"{n} 개의 피보나치 수열: {result}")

# %% cp4
planets = [('수성', 2439, 0.4), ('금성', 6052, 0.7), ('태양', 695000, 0), 
           ('지구', 6378, 1), ('화성', 3390, 1.5), ('목성', 71492, 5.2)] 

#행성의 크기(반지름)로 정렬
print("태양계 행성의 크기(반지름)로 큰 것부터 정렬")
planets.sort(key = lambda planet: planet[1], reverse=True)
print(planets) 

#태양과의 거리로 정렬
print("태양계 행성의 태양과의 거리로 정렬")
planets.sort(key = lambda planet: planet[2])
print(planets) 

# %% cp5
from random import sample
celsius = sorted(sample(range(1, 101), 9))
print('섭씨온도:', celsius)

fahrenhite = list(map(lambda cels: cels * 9/5 + 32, celsius)) 
print('화씨온도:', fahrenhite)

for deg in zip(celsius, fahrenhite):
    print('섭씨온도 {} => 화씨 {}'.format(deg[0], deg[1]))


# %% cp6 inner function
def make_multiplier(n): 
    def multiply(x): 
        return x * n 
    return multiply 

triple = make_multiplier(3) 
double = make_multiplier(2) 

# 표준입력
num = int(input("숫자를 입력하세요: ")) 
# 결과를 출력
print(f'함수 double({num}) 호출 결과: {double(num)}') 
print(f'함수 trple({num}) 호출 결과: {triple(num)}') 

# %%
