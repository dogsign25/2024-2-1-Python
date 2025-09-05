
# %% 8장 컴프리헨션과 맵

## 1절 
# %%
# 간단한 리스트 컴프리헨션
[i for i in range(5)]

# %%
# 리스트 컴프리헨션을 전통적인 빈 리스트와
# 반복에서 추가 구문으로 작성
lst = []
for i in range(5):
    lst.append(i)
lst

# %%
# 연산식의 다양한 표현
[i + 1 for i in range(5)]
[i ** 2 for i in range(5)]
[pow(i, 3) for i in range(5)]

# %%
# 컴프리헨션에 추가되는 항목을 리스트와 튜플, 딕셔너리, 집합으로 구성
[[i+1] for i in range(5)]
[(i+1, ) for i in range(5)]
[{i: i**2} for i in range(5)]
[{i+1} for i in range(5)]

# %% 코딩 예제 08-01introcomp.py
# 간단한 리스트 컴프리헨션
lst1 = [i for i in range(10)]
lst2 = [[i, i+1] for i in range(5)]
lst3 = [{i+1: str(i+1) + '월'} for i in range(5)]

print(lst1)
print(lst2)
print(lst3)

# %%
# 반복 전체의 항목을 리스트에 삽입
[i for i in range(6)]
# 반복 항목 중에서 짝수를 리스트에 삽입
[i for i in range(6) if i%2 == 0]
# 반복 항목 중에서 홀수를 리스트에 삽입
[i for i in range(6) if i%2 == 1]

[i for i in range(0, 6, 2)]
[i for i in range(1, 6, 2)]

# %% 코딩 예제 08-02pricecomp.py
# 원 가격에서 할인한 가격 항목을 가지는 리스트 컴프리헨션 
org_grices = [3200, 65000, 43000]
off_rate = .2

## 할인 항목 리스트 컴프리헨션 
final_prices = [i * (1-off_rate) for i in org_grices]
print(final_prices)

## 만원 이상인 가격에 대해 할인 항목 리스트 컴프리헨션 
final_prices = [i * (1-off_rate) for i in org_grices if i >= 10000]
print(final_prices)

# %%
# 조건문
age = 10
if age >= 18:
    adult = '성인'
else:
    adult = '미성년'
    
print(adult)

# %%
# 조건 연산식
age = 10
adult = '성인' if age >= 18 else '미성년'
print(adult)

# %%
# 리스트에 짝수면 0, 홀수면 1을 삽입
[0 if i%2 == 0 else 1 for i in range(10)]

# 리스트에 짝수면 even, 홀수면 odd를 삽입
['even' if i%2 == 0 else 'odd' for i in range(10)]

# %% 코딩 예제 08-03condcomp.py
# 영어 문자의 대소문자 구분하는 컴프리헨션 
s = 'Python'
lst = ['대' if str.isupper(c) else '소' for c in s]
print(list(s))
print(lst)

## 0은 'zero'로 추가
lst = ['zero' if i == 0 else 'odd' if i%2 == 1 else 'even' for i in range(5)]
print([i for i in range(5)])
print(lst)

# %%
# 고정된 항목의 중첩된 2차원 리스트
[[1] for i in range(3)] # 고정된 항목
[[1, 2] for i in range(3)] # 고정된 항목

# 변화되는 중첩된 2차원 리스트
[[i] for i in range(3)]
[[i, i+1] for i in range(3)]
[[i, i+1, i+2] for i in range(3)]

# 다양한 자료형으로 구성된 리스트의 항목
[(i, i+1) for i in range(4)]
[{i, i+1} for i in range(4)]
[{i: i**2} for i in range(4)]

# %%
# 중첩된 반복을 사용해 생성한 리스트
a = [i + j for i in range(3) for j in range(2)]
print(a)
b = [i * j for i in range(3) for j in range(2)]
print(b)

# 중첩된 반복을 사용해 생성한 항목 딕셔너리로 구성된 리스트
c = [{i: j} for i in range(3) for j in range(2)]
print(c)

# %% 코딩 예제 08-04nestedlist.py 
# 중첩된 반복을 사용해 생성한 중첩된 2차원 리스트
a = [[i, j] for i in range(3) for j in range(2)]
b = [[i, j+1] for i in range(3) for j in range(2)]

print(a)
print(b)

# %%
[[0 for col in range(3)] for row in range(2)]
[[1 for col in range(4)] for row in range(3)]

# %%
[[col for col in range(3)] for row in range(2)]
[[col+1 for col in range(4)] for row in range(3)]

# %%
[[col for col in range(row)] for row in range(3)]
[[col for col in range(row, row+2)] for row in range(3)]
[[col for col in range(row, row+4)] for row in range(3)]

# %% 코딩 예제 08-05nestedcomp.py
# 행과 열을 정해서 규칙성을 갖는 중첩된 리스트를 생성하는 리스트 컴프리헨션 
ROW= 2
COLUMN = 3
a = [[j for j in range(COLUMN)] for i in range(ROW)]
print(a)

ROW= 2
COLUMN = 4
b = [[i + j for j in range(COLUMN)] for i in range(ROW)]
print(b)

ROW= 4
COLUMN = 3
c = [[i*COLUMN + j for j in range(COLUMN)] for i in range(ROW)]
print(c)

# %%
# dictionary comprehension basics
import math
{i: i*2 for i in range(5)}
{i: i**2 for i in range(5)}
{i: math.sqrt(i) for i in range(5)}

# %%
cubes = {i: pow(i, 3) for i in range(1, 11) if i % 2 == 0}
print(cubes)

#%%
words = ['apple', 'banana', 'cherry', 'avocado']
first_dict = {word: word[0].upper() for word in words}
print(first_dict)

# %% 예제 코딩 08-06dictcomp.py
# 문자: 코드값으로 구성되는 사전
s = 'python'
chr_dict = {c: ord(c) for c in s}
print(chr_dict)

# 0 ~ 4 정수가 키, 난수로 값을 결정 
from random import randint 
rand_dict = {i: randint(0, i) for i in range(5)}
print(rand_dict)

# words 리스트의 각 단어를 키로 하고 해당 단어의 길이를 값으로 하는 딕셔너리
words = ['apple', 'banana', 'pear']
len_dict = {word: len(word) for word in words}
print(len_dict)

# 주어진 문장에서 각 단어를 키로 하고, 해당 단어의 빈도수를 값으로 하는 딕셔너리를 생성
sentence = "I love Python because Python is versatile"
word_freq = {word: sentence.count(word) for word in sentence.split()}
print(word_freq)

# %%
dict1 = {'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5}
double_dict1 = {k: v*2 for k, v in dict1.items()}
print(double_dict1)

# %%
dict1 = {'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5}
reverse_dict1 = {v: k for k, v in dict1.items()}
print(reverse_dict1)

#%% 예제 코딩 08-07gradecomp.py
# 학생의 이름과 성적을 사전으로 만든 리스트
students = [
    {"name": "홍길동", "score": 85},
    {"name": "전지현", "score": 70},
    {"name": "양수경", "score": 95},
    {"name": "김슬기", "score": 65},
    {"name": "김한국", "score": 90}
]

# 성적이 70 이상인 학생은 Pass로, 미만인 학생은 Fail로 값을 지정한 사전 생성
passing_students = {
    student["name"]: "Pass" if student["score"] >= 70 else "Fail"
    for student in students
}
print(passing_students)

# %%
# 1부터 10까지의 짝수를 포함하는 집합 생성
evens = {x for x in range(1, 11) if x % 2 == 0}
print(evens)  # 출력: {2, 4, 6, 8, 10}

# %%
words = ["apple", "banana", "grape", "orange", "kiwi"]
long_words = {word for word in words if len(word) >= 5}
print(long_words)  # 출력: {'apple', 'banana', 'orange'}

# %% 코딩 예제 08-08wordsetcomp.py
# 영어 문장에서 단어를 집합으로 만드는 컴프리헨션
sentence = "Lists are a workhorse data type in Python, and many programs manipulate a list at some point."

# 모두 소문자로 변환해서 .과 ,을 제거한 후 단어 리스트를 생성 
words = sentence.lower().replace('.', '').replace(',', '').split()
print(words)

# 문장의 단어를 구성하는 집합 컴프리헨션
unique_words = {word for word in words}
print(unique_words)

# %% 2절

# %%
# map이 도움말로 확인
help(map)

# map에서 내장함수 활용
my_map = map(pow, [1, 2, 3], [2, 2, 2])
my_map
list(my_map)

# map에서 사용자 정의 함수 활용
def my_mult(x, y):
    return x * y

list(map(my_mult, range(1, 5), range(1, 5)))

# map에서 람다 함수 활용
list(map(lambda inch: inch * 2.54, range(6)))

# map에서 메소드 활용
list(map(str.isalpha, 'py13'))

# 내장 함수 int() 인자 하나 또는 둘
int(10)
int('10', 16)

# map에서 내장 함수 int() 활용
list(map(int, [3, 5, 11]))
list(map(int, ['1', '5', '11'], [2, 8, 16]))

# map에서 중첩되게 map() 사용
s = [1, 5, 11]
list(map(str, [1, 5, 11]))
list(map(int, map(str, [1, 5, 11]), [2, 8, 16]))

# map에서 인자인 시퀀스의 수가 잘못된 오류
list(map(lambda x: x+1, [1, 5, 11], [2, 8, 16]))

# %% 코딩 예제 08-09strmapping.py
# 문자열을 역순과 대문자로 변환하는 map()
def my_reverse(s):
    return s[::-1]

langs = ['java', 'python', 'c/c++', 'kotlin']
print(list(map(my_reverse, langs)))

print(list(map(lambda s: s[::-1], langs)))
print(list(map(lambda s: s.upper(), langs)))

print(list(map(str.capitalize, langs)))
print(list(map(str.upper, langs)))

# %% 코딩 예제 08-10rmcomma.py
# 콤마가 삽입된 문자열 원화를 정수로 변환
def to_int(num):
    return int(num.replace(",", ""))

wons = ["1,000", "200,000", "3,000,000"]
print(list(map(to_int, wons)))
print(list(map(lambda x: int(x.replace(",", "")), wons)))

# %% 코딩 예제 08-11maptemperatue.py
# 섭씨와 화씨의 변환
def to_fahrenheit(c):
    return 9 / 5 * c + 32

def to_celsius(f):
    return (f - 32) * 5 / 9

celsius_temps = [-10, 0, 20, 30, 40]
fahr_temps = [0, 20, 40, 60, 80]

print(list(map(to_fahrenheit, celsius_temps)))
print(list(map(to_celsius, fahr_temps)))

deg1 = list(map(lambda c: 9 / 5 * c + 32, celsius_temps))
deg2 = list(map(lambda f: (f - 32) * 5 / 9, fahr_temps))
print(list(map(lambda x: f'{x:.2f}', deg1)))
print(list(map(lambda x: f'{x:.2f}', deg2)))

## 온도 변환 이후 f'str'로 소수점 이하 3자리만 출력 
print(list(map(lambda c: f'{9 / 5 * c + 32:.3f}', celsius_temps)))
print(list(map(lambda x: f'{(x - 32) * 5 / 9:.3f}', fahr_temps)))

# %% 코딩 예제 08-12strlist.py
# map()에서 각각의 문자열을 함수 list를 적용
ai = ['tensor', 'pytorch', 'yolo']
 
# map() 각각의 문자열을 리스트로 생성하므로 2차원 리스트 생성
print( list(map(list, ai)) )

####################
# filter()
####################

# %%
ft = filter(lambda x: x%2 == 0, range(1, 11))
ft

print(list(ft)) # 출력: [2, 4, 6, 8, 10]

# %%
nums = [-10, 3, 4, -3, 5]
positive_nums = list(filter(lambda x: x > 0, nums))
print(positive_nums)  

# %%
words = ["apple", "banana", "cherry", "date", "day", "elephant"]
filtered_words = list(filter(lambda x: len(x) >= 5, words))
print(filtered_words)  

# %%
# random list
random_list = [1, 'a', 0, '', False, True, '0', 3.4]
filtered_iterator = filter(None, random_list)

#converting to list
filtered_list = list(filtered_iterator)
print(filtered_list)

# %% 코딩 예제 08-13vowelfilter.py
# 검사할 단어나 문장
letters = list('python java')

# 문자가 모음이면 True를 반환
def filter_vowels(letter):
    vowels = ['a', 'e', 'i', 'o', 'u']
    # return True if letter in vowels else False
    return letter in vowels

# 핕터 객체 생성
filtered_vowels = filter(filter_vowels, letters)
# 핕터 객체에서 리스트로 생성
vowels = list(filtered_vowels)
print(vowels) # 리스트 출력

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

# %% 3절 이터레이터와 제너레이터

# %% iterables
help(hasattr)

hasattr(range, '__iter__')
hasattr(range, '__getitem__')
hasattr(list, '__iter__')
hasattr(list, '__getitem__')
hasattr(list, '__iter__')
hasattr(tuple, '__iter__')
hasattr(tuple, '__getitem__')

help(sum)
sum([1, 2, 3], 10)

help(map)
list(map(max, [10, 20], (1, 300)))

# %% iterator
lst = [1, 2, 3]
next(lst) # TypeError: 'list' object is not an iterator

dir(list)

help(next)
hasattr(lst, '__next__')
hasattr(lst, '__iter__')

help(hasattr)
help(iter)

iter_lst = iter([1, 2, 3])
iter_lst

next(iter_lst)
next(iter_lst)
next(iter_lst)
next(iter_lst)

# %%
hasattr(range, '__next__')
hasattr(list, '__next__')
hasattr(tuple, '__next__')
hasattr(dict, '__next__')
hasattr(set, '__next__')

iter(range(4))
iter([1, 2, 3])
iter((1, 2, 3))
iter({1:1, 2:4, 3:9})
iter({1, 2, 3})

next(iter({1:1, 2:4, 3:9}))

# %%
itdt = iter({1:1, 2:4, 3:9})

for i in itdt:
    print(i)

for i in itdt:
    print(i)

# %% generator
def my_generator():
    yield 1
    yield 2

g = my_generator()

type(g)
dir(g)

next(g)
next(g)
next(g) # StopIteration

for i in my_generator():
    print(i)

# %%
# 1부터 양의 정수 n까지의 발생기
def count_up_to(n):
    i = 1
    while i <= n:
        yield i
        i += 1
        
gen = count_up_to(5)
type(gen)      

# 함수 next()로 제너레이터의 반복 값을 출력
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))

# 모두 반복했으면 오류 발생 
print(next(gen))

# %%
# 반복 구문으로 제너테이터 반복 값 출력
for i in count_up_to(5):
    print(i, end = ' ')

# %%
# 반복 구문으로 제너테이터 반복 값 출력
def count_up_to(n):
    i = 1
    while i <= n:
        yield i
        i += 1

list(count_up_to(5))
tuple(count_up_to(4))
set(count_up_to(3))

# %% 코딩 예제 08-15evennumber.py
def all_even():
    n = 0
    while True:
        yield n
        n += 2

# 제너레이터 선언
evens = all_even() 
# 천번 호출
for _ in range(1000):
    next(evens)

# 다음 짝수 출력    
print(next(evens))

# %% 제너레이터 컴프리헨션 
squares = (x**2 for x in range(1, 11))
for i in range(10):
    print(next(squares), end=' ')

squares = (x**2 for x in range(1, 11))
for i in squares:
    print(i, end=' ')

# %%
nums = (i for i in range(1, 11))    
print(sum(nums))

gen = (i**2 for i in range(1, 11))
print(sum(gen))

# %%
gen = (i**3 for i in range(10))
gen

lst = list(gen)
lst

# %%
tri_nums = ((i, i**2, i**3) for i in range(5))    
for _ in range(5):
    print(next(tri_nums))

# %%
cond = all(i < 10 for i in [1, 3, 5, 7])
# cond = all((i < 10 for i in [1, 3, 5, 7]))
print(cond)

n_to_s = ", ".join(str(i) for i in range(5))
print(n_to_s)

# %% 08-16multable.py 구구단 출력 제너레이터
start, end = 2, 3
print(f"{start}단부터 {end}단까지의 구구단:")

gugu = (f"{i} x {j} = {i * j:<2d}\n" if j == 9 else f"{i} x {j} = {i * j:<2d} " 
        for i in range(start, end + 1) for j in range(1, 10))

for s in gugu:
    print(s, end='')

# %%
import sys

# 리스트 컴프리헨션
list_comp = [x for x in range(1000000)]
# generator 컴프리헨션
gen_comp = (x for x in range(1000000))

print(sys.getsizeof(list_comp))  # 리스트 컴프리헨션의 메모리 사용량 출력
print(sys.getsizeof(gen_comp))   # generator 컴프리헨션의 메모리 사용량 출력

help(sys.getsizeof)

gen_comp = (x for x in range(10000000))
print(sys.getsizeof(gen_comp))   # generator 컴프리헨션의 메모리 사용량 출력

# %%
def odd_number_generator(start, end):
    current = start
    while current <= end:
        if current % 2 == 1:
            yield current
        current += 1

start = int(input("시작 숫자를 입력하세요: "))
end = int(input("끝 숫자를 입력하세요: "))

odd_numbers = odd_number_generator(start, end)

print(f"{start}부터 {end}까지의 홀수:")
for odd in odd_numbers:
    print(odd, end=' ')

# %% 본문 내용 종료

# %% 심화 학습: 리스트와 제너레이터의 생성 시간과 메모리 사용 비교 
import time
import sys

# 시간 측정 함수
def measure_time_and_size(expression):
    start_time = time.time()
    obj = expression()
    elapsed_time = time.time() - start_time
    return elapsed_time, sys.getsizeof(obj)

# 리스트 컴프리헨션과 제너레이터 컴프리헨션 비교
list_time, list_size = measure_time_and_size(lambda: [x for x in range(1000000)])
gen_time, gen_size = measure_time_and_size(lambda: (x for x in range(1000000)))

# 결과 출력
print(f"리스트 컴프리헨션 - 시간: {list_time:.6f}초, 메모리: {list_size}바이트")
print(f"제너레이터 컴프리헨션 - 시간: {gen_time:.6f}초, 메모리: {gen_size}바이트")

# %%
lambda: [x for x in range(10)]
(lambda: [x for x in range(10)])()
