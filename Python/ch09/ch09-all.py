# %% 9장 패키지 활용과 새로운 기능: 패턴 매칭과 타입 힌트

# %% 1절 패키지 활용

# %%
a, b = 10, 4
a + b, sum([a, b])
a - b, eval('a - b')
a * b, eval('a * b')
a / b, eval('a / b')

# %%
import operator as op
dir(op)

from operator import add, sub, mul, truediv
a, b = 10, 4
add(a, b)
sub(a, b)
mul(a, b)
truediv(a, b)

# %%
from operator import floordiv, mod
from operator import pow as op_pow

a, b = 10, 3
a // b, eval('a // b'), floordiv(a, b)
a % b, divmod(a, b)[1], mod(a, b)
a ** b, pow(a, b), op_pow(a, b)

# %% 코딩 예제 09-01calculator.py
import operator

def calculate(num1, num2, operator_str):
    # 연산자를 선택하기 위해 연산자 문자열을 딕셔너리로 매핑
    operators = {
        '+': operator.add,
        '-': operator.sub,
        '*': operator.mul,
        '/': operator.truediv,
        '**': operator.pow
    }

    # 연산자 문자열이 딕셔너리에 있는지 확인하고 연산 수행
    if operator_str in operators:
        result = operators[operator_str](num1, num2)
        return result
    else:
        return "지원하지 않는 연산자"

if __name__ == '__main__':
    num1 = float(input("첫 번째 숫자 입력: "))
    operator_str = input("사용할 연산자 입력 (+, -, *, /, **): ")
    num2 = float(input("두 번째 숫자 입력: "))

    result = calculate(num1, num2, operator_str)

    if isinstance(result, float):
        print(f"결과: {float(result):.2f}")
    else:
        print(result)

# %%
from operator import lt, le, gt, ge, eq, ne
a, b = 10, 4
lt(a, b), a < b, le(a, b), a <= b 
gt(a, b), a > b, ge(a, b), a >= b 
eq(a, b), a == b, ne(a, b), a != b 

# %%
from operator import truth, is_, is_not
truth(''), bool('')
truth(' '), bool(' ')
a, b = 'py', 'p' + 'y'
is_(a, b), a is b
is_not(a, b), a is not b

# %%
from operator import inv, lshift, rshift
a, b = 10, 2
inv(a), ~10
lshift(a, b), a << b
rshift(a, b), a >> b

inv(True), inv(False)
~True, ~False

# %%
# collections.defaultdict 가져오기
from collections import defaultdict  

# 디폴트값이 int(값을 지정하지 않은 키에 대해서는 값이 0으로 지정)인 딕셔너리 
int_dict = defaultdict(int)          
print(int_dict)

print(int_dict['a'])
print(int_dict)

int_dict['a'] += 1 
int_dict['a'] += 1 
int_dict['b'] += 1 
print(int_dict)

int_dict['a']
int_dict['b']

 # %% 본문
from collections import defaultdict    

# 디폴트값이 list(값을 지정하지 않은 키에 대해서는 값이 빈 리스트 []로 지정)인 딕셔너리 
lst_dict = defaultdict(list, pl=['java'])
print(lst_dict)

print(lst_dict['pl'])
print(lst_dict['env'])

lst_dict['pl'] += ['kotlin']
# lst_dict['pl'].append('python')
lst_dict['env'] += ['window']
lst_dict['env'] += ['linux']

print(lst_dict)
print(lst_dict['pl'])
print(lst_dict['env'])

# %%
from collections import defaultdict

s = 'mississippi'
d = defaultdict(int)
for k in s:
    d[k] += 1

print(d)
print(d['i'])
print(d['m'])
sorted(d.values())
sorted(d.keys())
sorted(d.items())

# %% 
from collections import defaultdict    

# 디폴트값이 lst(값을 지정하지 않은 키에 대해서는 값이 빈 리스트 []로 지정)인 딕셔너리 
lst_dict = defaultdict(list)
print(lst_dict)

print(lst_dict['a'])
print(lst_dict)

lst_dict['a'] += ['animal']
lst_dict['a'] += ['any']
lst_dict['b'] += ['banana']
print(lst_dict)

# %%
from collections import Counter
s = 'mississippi'
cnt = Counter(s)
print(cnt)

# %%
words = ['강나루', '강가', '나비', '나침반', '파이썬', '파김치']

by_letter = {}
for word in words:
    if word[0] not in by_letter: # 현재 사전에 키가 없으면 
        by_letter[word[0]] = [word] # 처음으로 리스트로 대입
    else: # 이미 키가 한번 만들어진 경우
        by_letter[word[0]].append(word) # 리스트 마지막에 추가
    
dict(by_letter)

# %%
words = ['강나루', '강가', '나비', '나침반', '파이썬', '파김치']

by_letter = {}
for word in words:
    letter = word[0]
    by_letter.setdefault(letter, []).append(word) # 리스트 마지막에 추가
    
dict(by_letter)

# %% test
by_letter = {}
by_letter.setdefault('a', []).append('apple')
by_letter.setdefault('b', []).append('banana')
by_letter.setdefault('a', []).append('apricot')
by_letter

# %% 코딩 예제 09-02firstlettercount.py
from collections import defaultdict

words = ['강나루', '강가', '나비', '나침반', '파이썬', '파김치']

by_letter = defaultdict(list)
for word in words: # defaultdict는 바로 다음 코드가 가능
    by_letter[word[0]].append(word)
    
print(by_letter)        # 전체 출력
print(by_letter['강'])  # 각각의 키로 출력
print(by_letter['나'])  # 각각의 키로 출력
print(by_letter['파'])  # 각각의 키로 출력

# %% module random

#%% 모듈 random의 함수 randint(start, end)
import random
random.randint(1, 6)

# %%
random.randrange(1, 7)

#%% 로또복권 6개의 수 발생
import random
for i in range(6):
    n = random.randint(1, 45)
    print(n, end=' ')

#%% 중복 없이 로또복권 6개의 수 발생
from random import sample
sample(range(1, 46), 6)

from random import choice, choices
choice(range(1, 46))
sorted(choices(range(1, 46), k=6))

# %% 코딩 예제 09-03lottosimulation.py
import random

def generate_lotto_numbers():
    # 1에서 45까지의 숫자 중 6개를 무작위로 선택하여 반환
    return random.sample(range(1, 46), 6)

def check_lotto_numbers(user_numbers, winning_numbers):
    # 사용자 번호와 당첨 번호를 비교하여 일치하는 번호 개수를 반환
    return len(set(user_numbers) & set(winning_numbers))

def lotto_simulation():
    # 사용자로부터 로또 번호 입력 받기
    user_input = input("로또 번호 6개를 띄어쓰기로 구분해서 입력하세요: ")
    user_numbers = [int(num) for num in user_input.split()]

    if len(user_numbers) != 6 or any(num < 1 or num > 45 for num in user_numbers):
        print("올바른 번호를 입력하세요 (1에서 45까지의 숫자, 6개 입력).")
        return

    # 당첨 번호 생성
    winning_numbers = generate_lotto_numbers()

    # 당첨 여부 확인
    matched_numbers = check_lotto_numbers(user_numbers, winning_numbers)

    # 결과 출력
    if matched_numbers == 6:
        print("로또 1등에 당첨되었습니다! 축하합니다!")
    elif matched_numbers >= 3:
        print(f"{matched_numbers}개의 번호를 맞추셨습니다. 당첨금을 수령하세요!")
    else:
        print("아쉽지만 아무 번호도 맞추지 못했습니다. 다음 기회에 다시 도전해보세요.")

    print(f'로또 당첨번호: {sorted(winning_numbers)}')
    print(f'로또 당신번호: {sorted(user_numbers)}')

if __name__ == "__main__":
    print("로또 복권 당첨 시뮬레이션을 시작합니다.")
    lotto_simulation()

# %% numpy random
from numpy import random

random.rand()
random.rand(3)
random.rand(2, 3)

help(random.rand)

# %% numpy random.random()
from numpy import random

random.random()
random.random(size=(2,))
random.random((2, 3))

# %% 
from numpy import random
random.rand(2, 3)
random.random((2, 3))

# %%
from numpy import random

random.randint(2)
random.randint(1, 7)
random.randint(1, 7, 3)
random.randint(1, 7, size=(2, 3))

# %%
from numpy import random
sorted(random.choice(range(1, 46), 6))
sorted(random.choice(range(1, 46), 6, replace=False))

# %%
from numpy import random
random.choice(5, 3)
random.choice(5, 3, replace=False, p=[0.1, 0, 0.3, 0.6, 0])

random.choice(5, (3, 2))
random.choice(range(1, 46), size=(5, 6), replace=False)

random.choice(range(1, 30), size=(5, 6), replace=False) # 오류

# %%
from numpy import random
[sorted(random.choice(range(1, 46), 6, replace=False)) for _ in range(5)]
 
# %%
from numpy import random

random.randn() # 표준 정규분포 N(0, 1)의 난수 발생
random.randn(2) # 표준 정규분포의 난수 2개 생성
random.randn(2, 3) # 표준 정규분포의 난수 6개 생성

# %% 
from numpy import random

random.uniform() # 균일 분포 [0, 1)의 난수 발생
random.uniform(2) # 균일 분포 [0, 2)의 난수 발생
random.uniform(2, 3) # 균일 분포 [2, 3)의 난수 발생
random.uniform(1, 3, (2, 3)) # 균일 분포 [1, 3)의 난수 [2행 3열] 발생

help(random.uniform)

# %% 09-04plotnormal.py
import numpy as np
import matplotlib.pyplot as plt

# 한글 처리
plt.rcParams['font.family'] ='Malgun Gothic'
plt.rcParams['axes.unicode_minus'] =False

# 정규분포 함수
def normal_pdf(x, mu, sigma):
    return 1 / (sigma * np.sqrt(2 * np.pi)) * np.exp(-(x - mu)**2 / (2 * sigma**2))

# x 값 범위 설정
x = np.linspace(-5, 5, 1000)  

# 4개의 정규분포의 평균과 표준편차 설정
parameters = [(0, 1, "평균: 0, 표준편차: 1"),
              (0, 2, "평균: 0, 표준편차: 2"),
              (0, 0.5, "평균: 0, 표준편차: 0.5"),
              (-1, 1, "평균: -1, 표준편차: 1")]

# 4개의 정규분포의 그림 색상 설정
colors = ['r', 'g', 'b', 'y']

# 전체 그림 크기 지정
plt.figure(figsize=(10, 6))

# 4개의 정규분포 그리기
for i, (mu, sigma, label) in enumerate(parameters):
    pdf = normal_pdf(x, mu, sigma)
    plt.plot(x, pdf, color=colors[i], label=label)

# 제목과 축 레이블 쓰기
plt.title('다양한 정규 분포')
plt.xlabel('X 축')
plt.ylabel('Y 축')
plt.legend()
plt.grid(True)
plt.show()

# %% 09-05plotstdnormal.py
import numpy as np
import matplotlib.pyplot as plt

# 평균(mu)와 표준 편차(sigma) 설정
mu, sigma = 0, 1

# 표준 정규 분포에서 1,000,000개의 샘플 생성
samples = np.random.normal(mu, sigma, 1000000)

# 그래프 그리기
plt.hist(samples, bins=50, density=True, alpha=0.3, color='skyblue', label='표준 정규 분포')
plt.title('표준 정규 분포')
plt.xlabel('X 축')
plt.ylabel('Y 축')

# 표준 정규 분포의 확률 밀도 함수 그리기
x = np.linspace(-5, 5, 100)
pdf = 1 / (sigma * np.sqrt(2 * np.pi)) * np.exp(-(x - mu)**2 / (2 * sigma**2))
plt.plot(x, pdf, 'r-', linewidth=2, label='확률 밀도 함수')

plt.legend()
plt.grid(True)
plt.show()

# %% 2절

# %%
status = 400

match status:
    case 200:
        print("OK!")
    case 400:
        print("Bad request")
    case 404:
        print("Not found")
    case _:
        print("Something's wrong with the internet")
    
# %%
num = 2

if num == 1:
    print('일')
elif num == 2:
    print('이')
elif num == 3:
    print('삼')
else:
    print('일, 이, 삼이 아닙니다.')

# %%
num = 2

match num:
    case 1:
        print("일")
    case 2:
        print("이")
    case 3:
        print("삼")
    case _:
        print('일, 이, 삼이 아닙니다.')

# %%
month = 5 

match month:
    case 11 | 12 | 1 | 2 | 3:
        print('겨울')
    case 4 | 5 :
        print('봄')
    case 6 | 7 | 8:
        print('여름')
    case 9 | 10 :
        print('가을')
    case _:
        print('다시 입력!')   

# %% 코딩 예제 09-06opmatch.py
def add(x, y):
    return x + y
def subtract(x, y):
    return x - y
def multiply(x, y):
    return x * y
def divide(x, y):
    if y == 0:
        return "0으로 나눌 수 없습니다."
    return x / y

def evaluate(x, operator, y):
    match operator:
        case '+':
            return add(x, y)
        case '-':
            return subtract(x, y)
        case '*':
            return multiply(x, y)
        case '/':
            return divide(x, y)
        case _:
            return "지원하지 않는 연산자입니다."

print("두 실수의 사칙연산 계산기")
print("사용 가능한 연산: +, -, *, /")
expression = input("연산을 입력하세요 (예: 34.5 + 5.7): ")

# 사용자 입력에서 연산자와 숫자 추출
parts = expression.split()
if len(parts) != 3:
    print("올바른 형식으로 입력하세요.")
else:
    x, operator, y = parts
    x, y = float(x), float(y)
    result = evaluate(x, operator, y)
    print(f"결과: {x} {operator} {y} = {result:.2f}")

# %%
x, y = 2.7, 5.6
a, (b, c) = (3, (4, 5))

lst = [1, 2, 3, 4]
match lst:
    case (a, *b):
        print(a, b)

a, *b = lst
a, b

# %%
point = (5, 7)

match point:
    case (0, 0):
        print("원점 (0, 0)")
    case (0, y):
        print(f"X=0, Y={y}")
    case (x, 0):
        print(f"X={x}, Y=0")
    case (x, y):
        print(f"X={x}, Y={y}")
    case _:
        print("좌표가 아닙니다.")

# %%
item = (1, )
# item = (1, 2)
# item = (1, 2, 3)
# item = (1, 2, 3, 4)

match item:
    case (x, y, z):
        print(f"{x} {y} {z}")
    case (x, y):
        print(f"{x} {y}")
    case (x,):
        print(f"{x}")
    case _:
        print(f"No match")

# %%
values = ["37", "+2", "-9", "/", "*"]

for val in values:
    match val[0], val[1:]:
        case "/", "":
            pass
        case c, "":
            print(f'ord({c}) = {ord(c)}')
        case "+", c:
            print(c)
        case "-", c:
            print("invert:", c)
        case _:
            print(val)

# %%
a, *b = 1, 2, 3, 4
a
b

match 97:
    case 97 as c:
        chr(c)

# %%
def hello(friends):
    match friends:
        case "영희" | "미수" as name:
            print(f"안녕, {name}!")
        case (name, *others):
            print(f"안녕, {name}, {others} 친구들!")

hello('영희')
hello(('현철', '해동', '미현'))
hello([1, 2, 3, 4])


# %%
def lst_match(lst):
    match lst:
        case [1, 5] as a:
            print(f'a = {a}')
        case []:
            print([])
        case [1, _, 3] as b:
            print(f'b = {b}')

lst_match([1, 5])
lst_match([]) 
lst_match([1, 2, 3])

# %%
def lang_year(lang):
    match lang:
        case {'C#': year}:
            print(f'C#: {year}')
        case {'java': 1995, **rest}:
            print(rest)
        case {'python': 1990} as data:
            print(f'{data}')

subject = {'C#': 2002, 'C': 1973}
lang_year(subject)

subject = {'java': 1995, 'C': 1973, 'python': 1990}
lang_year(subject)

subject = {'python': 1990, 'kotlin': 2011}
lang_year(subject)

# %% 코딩 예제 09-07matchfordict.py
taxes = [{'소득세': 25, '설명': '소득에 따른 세금'}, 
       {'부가세': 10, '설명': '부가가치에 대한 세금'}, 
       {'재산세': 8, '설명': '지방세로 재산에 부과되는 세금 ' }]

for tax in taxes:
    match tax:
        case {"소득세": rate, "설명": desc}:
            print(f'{rate}%: {desc}')
        case {"부가세": rate, "설명": desc}:
            print(f'{rate}%: {desc}')
        case {"재산세": rate, "설명": desc}:
            print(f'{rate}%: {desc}')

# %%
value = [10, 20]

match value:
    case (x, y) if x > y:
        print(f"{x} > {y}")
    case (x, y) if x <= y:
        print(f"{x} <= {y}")

# %%
item = 3.0
# item = 'python'

match item:
    case float(x) if x < 3:
        print(f"{x} < 3")
    case float(x) if x >= 3:
        print(f"{x} >= 3")
    case str(x) if len(x) >= 5:
        print(f"문자열 len('{x}') >= 5")

# %%
# item = 3.0
item = 'python'

match item:
    case float(x) if x < 3:
        print(f"{x} < 3")
    case float(x) if x >= 3:
        print(f"{x} >= 3")
    case str(x) if len(x) >= 5:
        print(f"문자열 len('{x}') >= 5")

# %% 코딩 예제 09-08numcompare.py
# 두 개의 숫자 입력
num1 = 60.8 
num2 = 50.8

# match case를 사용하여 대소 관계를 판단합니다.
def func_match(num1, num2):
    match (num1, num2):
        case (a, b) if a < b:
            return f"{num1}은 {num2}보다 작습니다."
        case (a, b) if num1 > num2:
            return f"{num1}은 {num2}보다 큼니다."
        case _:
            return f"{num1}과 {num2}은 같습니다."

# 결과를 출력합니다.
print(func_match(num1, num2))
    
# %% 코딩 예제 09-09matchgamecmd.py
def parse_command(*args):
    match args:
        case (("go", ("north" | "east" | "west" | "south") as direction, int(x)) |
              ("go", int(x), ("north" | "east" | "west" | "south") as direction)) : 
            print(f"Moving {x} {direction}")

        case ("press", str(btn)) if btn in {"button", "switch", "lever"}:
            print(f"Pressing {btn}")

        case _:
            print('No match')

parse_command("go", "north", 4)
parse_command("go", 2, "west")
parse_command("press", "switch")
parse_command("press", "transform")

# %% 타입 힌트
age = 1
age: int = 1
age

age = '나이'
age

# %% 쉘을 다시 실행해 실행해 보기
age: int
age

# Doing so can be useful in conditional branches
point : int = 77
ispass : bool
if point >= 60:
    ispass = True
else:
    ispass = False

ispass

# %%
n: int = 1
f: float = 1.0
b: bool = True
s: str = "python"
bt: bytes = b"python"

# %%
# For collections on Python 3.9+, the type of the collection item is in brackets
lst: list[int] = [1]
lst

# For tuples of fixed size, we specify the types of all the elements
tp1: tuple[int, str, float] = (3, "yes", 7.5)  # Python 3.9+
tp1

# For tuples of variable size, we use one type and ellipsis
tp2: tuple[int, ...] = (1, 2, 3)  # Python 3.9+
tp2

# For mappings, we need the types of both keys and values
dt: dict[str, int] = {"python": 2021}  # Python 3.9+
dt

myset: set[int] = {6, 7}
myset

# %% 타입힌트 추가 : 교재에 없음
from typing import List

def sum_list(numbers: List[int]) -> int:
    return sum(numbers)

print(sum_list([1, 2, 3]))  # 6

from typing import Dict

def get_value(data: Dict[str, int], key: str) -> int:
    return data[key]

my_dict = {"a": 1, "b": 2}
print(get_value(my_dict, "a"))  # 1

from typing import Tuple

def get_point() -> Tuple[int, int]:
    return (10, 20)

print(get_point())  # (10, 20)

from typing import Set

def unique_numbers(numbers: Set[int]) -> Set[int]:
    return set(numbers)

print(unique_numbers({1, 2, 3, 3}))  # {1, 2, 3}

# %%
# On Python 3.10+, use the | operator when something could be one of a few types
from typing import Union, Optional
from typing import Union

value: list[Union[int, str]] = [3, 5, "test", "fun"]
value

help(Union)

value: list[int | str] = [3, 5, "test", "fun"]  # Python 3.10+
value

from typing import Optional

# Optional[X] is the same as X | None or Union[X, None]
value: Optional[str] = 'py' # str | None
value

help(Optional)

# %% 사용 안함
# Use Optional[X] for a value that could be None
value = 'py'
# value = 30
value: Optional[str] = "something" if isinstance(value, int) else None
if value is not None: # 이 경우는 항상 value는 문자열
    print(value.upper())

# %% function

# %%
def stringify(num: int) -> str:
    return str(num)

def plus(num1: int, num2: int) -> int:
    return num1 + num2

# %%
def show(value: str, excitement: int = 10) -> None:
    print(value + "!" * excitement)

show('Wow')

help(eval)

# %%
def add(a: float, b: float) -> float:
    return a + b

def mul(a: float, b: float) -> float:
    return a * b

def addmul(func, a, b):
    return func(a, b)

addmul(add, 3.1, 5.6)
addmul(mul, 3.1, 5.6)

# %%
from typing import Callable

def addmul(func: Callable[[float, float], float], a: float, b: float) -> float:
    return func(a, b)

type(Callable)

help(addmul)

addmul(add, 4.1, 5.4)

# %% 코딩 예제 09-10typehintforlist.py
# 온도 변환 프로그램
def celsius_to_fahrenheit(celsius_list: list[float]) -> list[float]:
    """
    섭씨 온도를 화씨 온도로 변환하는 함수.

    Args:
        celsius_list (List[float]): 섭씨 온도의 리스트

    Returns:
        List[float]: 화씨 온도의 리스트
    """
    fahrenheit_list = [(celsius * 9/5) + 32 for celsius in celsius_list]
    return fahrenheit_list

print("섭씨를 화씨로 변환하는 프로그램입니다.")

try:
    celsius_list = input("섭씨 온도를 입력하세요 (쉼표로 구분하여 여러 개 입력 가능): ").split(",")
    celsius_list : list[float, ...] = [float(celsius.strip()) for celsius in celsius_list]
    
    fahrenheit_list : list = celsius_to_fahrenheit(celsius_list)
    for i, celsius in enumerate(celsius_list):
        print(f"{celsius:.2f} 섭씨는 {fahrenheit_list[i]:.2f} 화씨입니다.")
except ValueError:
    print("유효한 숫자를 입력해주세요.")

# %% 3.12 new feature
math.e

from math import py

# %%
pl = {"java": 1995, "python": 1990}
f"{pl["java"]} {pl["python"]}"

pl = {"java": 1995, "python": 1990}
f'{pl['java']} {pl['python']}'

# %%
pl_lst = ["java", "kotlin", "c", "go", "typescript"]
print(f"주요 프로그래밍 언어:\n {"\n ".join(pl_lst)}")

print(f"주요 프로그래밍 언어: {"\N{BLACK HEART SUIT}".join(pl_lst)}")

# 본문 종료
##################################################################

# %% 패턴 매칭과 타입 힌트
from typing import TypedDict

# 특정 키(name, age의 타입을 강제하는 딕셔너리)를 정의
class User(TypedDict):
    name: str
    age: int

user: User = {"name": "Alice", "age": 30}
user

user1: User = {"name": "Bob", "age": 25}  
user2: User = {"name": "Charlie", "age": 40}  
user1
user2

# 추가 학습
# %%
from typing import Callable, Iterator, Union, Optional

# Note that arguments without a type are dynamically typed (treated as Any)
# and that functions without any annotations are not checked
def untyped(x):
    x.anything() + 1 + "string"  # no errors
untyped(10)

# This is how you annotate a callable (function) value
x: Callable[[int, float], float] = f
def register(callback: Callable[[str], int]) -> None: ...

# A generator function that yields ints is secretly just a function that
# returns an iterator of ints, so that's how we annotate it
def gen(n: int) -> Iterator[int]:
    i = 0
    while i < n:
        yield i
        i += 1

# You can of course split a function annotation over multiple lines
def send_email(address: Union[str, list[str]],
               sender: str,
               cc: Optional[list[str]],
               bcc: Optional[list[str]],
               subject: str = '',
               body: Optional[list[str]] = None
               ) -> bool:
    ...

# Mypy understands positional-only and keyword-only arguments
# Positional-only arguments can also be marked by using a name starting with
# two underscores
def quux(x: int, /, *, y: int) -> None:
    pass

quux(3, y=5)  # Ok
quux(3, 5)  # error: Too many positional arguments for "quux"
quux(x=3, y=5)  # error: Unexpected keyword argument "x" for "quux"

# This says each positional arg and each keyword arg is a "str"
def call(self, *args: str, **kwargs: str) -> str:
    reveal_type(args)  # Revealed type is "tuple[str, ...]"
    reveal_type(kwargs)  # Revealed type is "dict[str, str]"
    request = make_request(*args, **kwargs)
    return self.do_api_query(request)
