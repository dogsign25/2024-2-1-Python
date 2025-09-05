# %% 단원 4 문자열과 리스트

# %% 1절 문자열
stmt1 = 'Explicit is better than implicit.'
print(stmt1)
stmt2 = "Simple is better than complex."
print(stmt2)

stmt1 = '"Explicit" is better than implicit.'
print(stmt1)
stmt2 = "'Simple' is better than complex."
print(stmt2)

stmt3 = '''Flat is better than nested.
Sparse is better than dense.'''
print(stmt3)
stmt4 = """If the implementation is hard to explain, it's a bad idea.
If the implementation is easy to explain, it may be a good idea."""
print(stmt4)

# %%
str(3.14)
str(12 + 8)

print(str(18) + '학점')
print(18 + '학점')

len('python')

ord('A'), ord('a') 
ord('가'), ord('힣') 
ord('₩'), ord('€') 

chr(65), chr(97)
chr(44032), chr(55203)
chr(8361), chr(8364)

# %% min() max()
min('python'), max('python')
min('1234'), max('1234')
min('python', 'java')
max('python', 'java')
min(3, 96.4, 13)
max(3, 96.4, 13)

# %% escape sequence
'\\' #backslash
'\'' #single-quote
'\"' #double quote
'\a' #bell alert sounds
'\b' #backspace(BS) removes previous character
'\n' #newline
'\r' #carriage return(CR). 
'\f' #form feed
'\t' #tab
'\v' #vertical tab

print('This is a single quote: \'')
print("This is a double quote: \"")
print("This is a backslash: \\")
print("Line 1\nLine 2")
print("Tab\tSeparated")
print("Hello\rWorld")
print("Back\bSpace")
print("FormFeed\fExample")
print("Vertical\vTab")

print("\110\145\154\154\157")  # "Hello"를 출력합니다.
print("\x48\x65\x6C\x6C\x6F")  # "Hello"를 출력합니다.
print("\u2713")  # 체크 마크 (✔) 출력
print("\U0001F600")  # 스마일 이모지 (😀) 출력

print('\N{DAGGER}')

# %% 코딩 예제 04-01-string.py
# 1. ASCII 코드를 사용하여 문자열을 생성
message = "Hello, Unicode!"

# 2. 문자열 출력
print(message)

# 3. 문자열의 길이 확인
length = len(message)
print(f"문자열 길이: {length} 문자")

# 4. 문자열의 첫 번째 문자 출력
first_char = message[0]
print(f"첫 번째 문자: {first_char}")

# 5. 문자 'A'의 유니 코드 값 출력
ascii_value = ord('R')
print(f'\'R\'의 유니 코드 값: {ascii_value}')

# 6. 유니 코드 값 65를 문자로 변환
char_from_unicode = chr(100)
print(f"유니 코드 100을 문자로 변환: {char_from_unicode}")

# %% 참고
import keyword
dir(keyword)
keyword.softkwlist
keyword.kwlist

keyword.iskeyword('in')

# %%
dir(str)
'''
['__add__', '__class__', '__contains__', '__delattr__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__',
 '__getattribute__', '__getitem__', '__getnewargs__', '__getstate__', '__gt__', '__hash__', '__init__', 
 '__init_subclass__', '__iter__', '__le__', '__len__', '__lt__', '__mod__', '__mul__', '__ne__', '__new__', '__reduce__', 
 '__reduce_ex__', '__repr__', '__rmod__', '__rmul__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__',
 
 'capitalize',
  
 'split', 'rsplit', 'splitlines', 
 'partition', 'rpartition',  

 'join', 'replace', 'zfill' 

 'count', 'find', 'index', 'rfind', 'rindex'

 'title', 'swapcase', 
 'casefold', 'lower', 'upper', 
   
 'center', 'encode', 'expandtabs', 
 'format', 'format_map',
 
 'endswith', 'startswith', 
 'isalnum', 'isalpha', 'isascii', 'isdecimal', 'isdigit', 'isidentifier',
 'islower', 'isnumeric', 'isprintable', 'isspace', 'istitle', 'isupper',

 'removeprefix', 'removesuffix'
 
 'ljust', 'rjust',
  'strip', 'rstrip', 'lstrip'

 'maketrans', 'translate']'''

# %%
help(str.capitalize)
help(str.partition)

'python'.capitalize()
'pyThon'.capitalize()

name = 'john mackay'
name.capitalize()
name

# %%
help(str.split)

'감 배 귤 밤 잣'.split()
'감,배,귤,밤,잣'.split(',')
'감, 배, 귤, 밤, 잣'.split(', ')

'감 배 귤 밤 잣'.split(maxsplit=2)
'감 배 귤 밤 잣'.rsplit()
'감 배 귤 밤 잣'.rsplit(maxsplit=2)

m, n = '100 200'.split()
m, n

# %% 코딩 예제 04-02-inputsplit.py
# 표준 입력으로 세 개의 실수 입력받기
input_str = input("세 개의 실수를 입력하세요 (공백으로 구분): ")
numbers = input_str.split()

# 문자열을 실수로 변환하여 더하기
num1 = float(numbers[0])
num2 = float(numbers[1])
num3 = float(numbers[2])

result = num1 + num2 + num3

print("세 개의 실수의 합:", result)

# %% join replace zfill

# join
# '..'.join([1, 2, 3]) # 'ab..pq..rs'
'..'.join(['ab', 'pq', 'rs']) # 'ab..pq..rs'

num = '12345'
'->'.join(num)

# replace
s = '해 달 별 해 꿈 해'
s.replace('해', '물')

s = '파이썬 파이썬 파이썬'
s.replace('파이썬', 'Python!')
s.replace('파이썬', 'Python!', 1)
s.replace('파이썬', 'Python!', 2)

# zfill
'123'.zfill(5)
'ABC'.zfill(5)
'-345'.zfill(8)
'+6789'.zfill(8)

# %%
s = '단순한 것이 복잡한 것보다 낫다.'
s.count('복잡')
s.count('것')

pl = 'python java c++ kotlin swift'
pl.find('python')
pl.index('python')
pl.find('java')
pl.index('java')

pl.find('go')
pl.index('go')

'python ipython'.rfind('on')
'python ipython'.rindex('py')

# %% 코딩 예제 04-03-stranalysis.py
# 텍스트 입력 받기
text = input("텍스트를 입력하세요: ")
# 입력받은 텍스트 출력
print("입력한 텍스트:")
print(text)

# 단어 리스트 입력 받기
words_input = input("단어 리스트를 입력하세요 (단어들을 공백으로 구분): ")
words_list = words_input.split()

# 단어 리스트 출력
print("단어 리스트:")
print(words_list)

# 입력한 단어 리스트의 개수 세기
for word in words_list:
    count = text.count(word)
    print(f"'{word}' 단어 개수: {count}개")

# 특정 단어 위치 찾기
search_word = input("찾고 싶은 단어를 입력하세요: ")
position = text.find(search_word)

if position != -1:
    print(f"'{search_word}' 단어의 위치: {position}번째 문자부터 시작")
else:
    print(f"'{search_word}' 단어를 찾을 수 없습니다.")

# 단어를 공백으로 연결하여 문장으로 만들기
new_sentence = ' '.join(words_list)

# 새로운 문장 출력
print("새로운 문장:")
print(new_sentence)

# %%
'python'.upper() #모두 대문자로 변환하여 반환
'PYTHON'.lower() #모두 소문자로 변환하여 반환
'PyThOn'.swapcase() #소문자와 대문자를 서로 변환하여 반환

'PyThOn'.casefold() #모두 소문자로 변환하여 반환

'python lecture'.capitalize() #첫 단어의 첫 문자를 대문자로 변환하여 반환
'python lecture'.title() #단어마다 첫 문자를 대문자로 변환하여 반환

# %% center ljust rjust strip rstrip lstrip
' 파이썬 강좌 '.center(30, '*')
' 파이썬 강좌 '.center(30)
' 파이썬 강좌 '.center(30, '=')

'python'.ljust(10)
'python'.ljust(10, '*')
'python'.rjust(10)
'python'.rjust(10, '-')

'  python  '.strip()
'  python  '.lstrip()
'  python  '.rstrip()
'  ***python---  '.strip('* -') 


# %% 코딩 예제 04-04-strmethod.py
# 문자열을 가운데 정렬하여 출력하기
text = "Python"
centered_text = text.center(20, '-')
print(centered_text)

# 대문자를 소문자로 변환하기
text = "HELLO WORLD"
lowercase_text = text.lower()
print(lowercase_text)

# 문자열을 대문자로 변환하기
text = "hello world"
uppercase_text = text.upper()
print(uppercase_text)

# 문자열의 양쪽 공백 제거하기
text_with_spaces = "   Hello, World!   "
trimmed_text = text_with_spaces.strip()
print(trimmed_text)

# %% 좀 더 알아봅시다!
'python'.startswith('py')
'python'.endswith('on')

'fortran99'.isidentifier()
'99fortran'.isidentifier()

'Python'.islower()
'PYTHON'.isupper()
'PYTHON Lecture'.istitle()
'\t '.isspace()

'kotlin'.isalpha()
'35'.isdecimal()
'345b'.isdigit()
'34f'.isnumeric()
'ANSI99C'.isalnum()

'\f'.isprintable()

# %% 보충
'''
decimal 숫자 : 숫자 (0~9) + 숫자 (0~9) 유니코드
지수(예: 2) : isdigit() True
분수(예: ¾) : isnumerc() True

isdecimal() 메서드 : 숫자(0~9), 숫자(0~9) 유니코드
isdigit() 메서드   : 숫자(0~9), 숫자(0~9) 유니코드, 지수
isnumeric() 메서드 : 숫자(0~9), 숫자(0~9) 유니코드, 지수, 분수
'''
a = '1'
b = '3²'
c = '¾'
print(a.isdecimal(), a.isdigit(), a.isnumeric())
print(b.isdecimal(), b.isdigit(), b.isnumeric())
print(c.isdecimal(), c.isdigit(), c.isnumeric())

# %% 2절 리스트와 튜플

# %%
data_list = [1, 2.4, 'py', [1, 2, 3], range(5)]

coffee = ['에스프레소', '아메리카노', '카페라떼', '카페모카']
coffeeprice = [['에스프레소', 2500], ['아메리카노', 2800], ['카페라떼', 3200]]
program_lanugages = [('basic', 1964), ('java', 1995), ('kotlin', 2016), ('python', 1991), ('c', 1972)]

# %%
# help(list)

list()
[]

list((0, 1, 2, 3, 4))
list(range(10))
list({"circle", "square", "triangle", "rectangle", "pentagon"})
list({"name": "John", "age": 30, "city": "New York"})
list({"name": "John", "age": 30, "city": "New York"}.items())
list("Pythonista")

# %% 예제 코딩 04-05-funclist.py
text = 'Python'
# convert string to list
text_list = list(text)
print(text_list)

# empty list
print(list())

# vowel string
vowel_string = 'aeiou'
print(list(vowel_string))

# vowel tuple
vowel_tuple = ('a', 'e', 'i', 'o', 'u')
print(list(vowel_tuple))

# vowel list
vowel_list = ['a', 'e', 'i', 'o', 'u']
print(list(vowel_list))

# vowel set
vowel_set = {'a', 'e', 'i', 'o', 'u'}
print(list(vowel_set))

# vowel dictionary
vowel_dictionary = {'a': 1, 'e': 2, 'i': 3, 'o':4, 'u':5}
print(list(vowel_dictionary))

# %% insert(), append() 
fruits = []
fruits.insert(0, "apple")
fruits.insert(1, "banana")
fruits

languages = ["Python", "Java", "C++", "Go"]
languages.insert(2, 'JavaScript')
languages
languages.append('Kotlin')
languages

# %%
devices = ['phone']
devices.extend(('laptop', 'tablet'))
devices

devices.extend(range(3))
devices
devices.extend(100)

# %% 참고
help(list.extend)

# %%
fruits = ["orange", "kiwi", "grape"]
fruits.remove('orange')
fruits

fruits.remove('cherry')

languages = ["Python", "Java", "C++", "Go"]
languages.pop()
languages

languages.pop(1)
languages

# %%
ai = ['chatgpt', 'bard', 'clovax']
del ai[1]
ai

del ai
ai

# %% 코딩 예제 04-06-todolist.py
# 1. 할일 목록을 리스트로 생성
todo_list = ["공부하기", "운동하기", "식사하기", "독서하기"]

# 2. 할일 목록 출력
print("할일 목록:")
for task in todo_list:
    print(task)

# 3. '식사하기' 항목 제거
todo_list.remove("식사하기")

# 4. '운동하기' 항목 팝 (인덱스 1의 항목)
popped_task = todo_list.pop(1)

# 5. '쇼핑하기' 항목을 리스트의 끝에 추가
todo_list.append("쇼핑하기")

# 6. '공부하기' 항목을 리스트의 첫 번째 위치에 삽입
todo_list.insert(0, "코딩하기")

# 7. 새로운 할일 목록 확장
new_tasks = ["영화 보기", "친구 만나기"]
todo_list.extend(new_tasks)

# 8. 수정된 할일 목록 출력
print("\n수정된 할일 목록:")
for task in todo_list:
    print(task)

# 9. 할일 목록의 길이 확인
task_count = len(todo_list)
print(f"\n할일 목록의 길이: {task_count}개")

# %% 튜플
season = ('봄', '여름', '가을', '겨울') 
season

t = 1,
t
type(t)

a = 1
type(a)
b = (1)
type(b)

tp1 = (1,)
tp2 = (1, 2)
type(tp1), type(tp2)

# %%
empty1 = tuple()
empty1

empty2 = ()
empty2

tuple('python')
tuple(range(5))
tuple(['bar', 'bars', 'foo'])

# %% packing and unpacking 
day = ('월', '화', '수')

a, b, c = day
a, b, c
a

a, b = day

# %%
t = [2, 3], 'python'
t, type(t), id(t)
t[0] = [2, 3, 3.10]

t[0].append(3.10)
t, type(t), id(t)

# %% 코딩 예제 04-07-tuplecolor.py
# 1. 목록을 튜플로 저장
color = ('green', 'blue', 'indigo', 'violet')

# 2. 튜플에서 원소 접근
print("색상 목록:")
for friend in color:
    print(friend, end = ' ')

# 3. 튜플에서 원소 추가 (새로운 친구 추가)
new_color = "orange"
color += (new_color,)

# 4. 친구 목록 다시 출력
print("\n색상 목록 (새로운 색상 포함):")
for c in color:
    print(c, end = ' ')

# 5. 튜플의 길이 확인
num = len(color)
print(f"\n색상 수: {num}개")

# 6. 튜플을 정렬하여 알파벳순으로 출력
sorted_color = sorted(color)
print("\n알파벳순으로 정렬된 색상 목록:")
for c in sorted_color:
    print(c, end = ' ')

# %% 3절 첨자와 슬라이싱

# %%
bytes(5) # 정해진 길이만큼 0으로 채워진 바이트 객체를 생성
bytes([0, 0, 0, 0, 0]) # 리스트 항목으로 채워진 바이트 객체를 생성
bytes(b'python') # 지정한 문자열의 문자로 채워진 바이트 객체를 생성

b = bytes(b'python')
b[1]
ord('y')

b[0] = ord('P')

ba = bytearray(b'python')
ba
ba[0]
ba[0] = ord('P')
ba

# %% 추가 학습
b'hello' == bytes([104, 101, 108, 108, 111])

# %%
text = "Hello, World!"
binary_data = bytes(text, 'utf-8')
binary_data

# %% 코딩 예제 04-08-bytes.py
# 1. 문자열을 bytes로 변환
text = "Hello, World!"
# binary_data = bytes(text) # 오류 발생
binary_data = bytes(text, 'utf-8')
print(binary_data)

# 2. bytes를 문자열로 다시 변환
decoded_text = binary_data.decode('utf-8')
print(decoded_text)

# 3. 바이트 데이터 조작
data = bytearray(b'\x00\x0F\xF0\xFF')
data[2] = 0xAA
print(data)

# 4. 바이트 데이터 조작
prime_numbers = [2, 3, 5, 7]
byte_array = bytearray(prime_numbers)
print(byte_array)

# %% indexing
p = 'python'
p[0]
p[5]
p[-6]
p[-1]

season = ['봄', '여름', '가을', '겨울']
season[0]
season[3]
season[-4]
season[-1]

goods = ('볼펜', '만년필', '연필')
goods[1]

drinks = {'우유', '콜라', '사이다'}
drinks[1]

# %%
# 수정
season = ['봄', '여름', '가을', '겨울']
season[1] = 'summer'
season

# 수정 불가능
p = 'python'
p[0] = 'p'

goods = ('볼펜', '만년필')
goods[1] = '연필'

# %%
cities = ["New York", "Los Angeles", "Chicago", "New York"]
cities.count('New York')
cities.index('Los Angeles')

seasons = ("봄", "여름", "가을", "겨울", "겨울")
seasons.count('겨울')
seasons.index('가을')

# %% 코딩 예제 04-09-indexcount.py
# 1. 리스트 생성
fruits = ["apple", "banana", "cherry", "apple", "date", "cherry", "elderberry"]
# 2. 리스트에서 특정 요소의 인덱스 찾기
index = fruits.index("cherry")
print(f"Index of 'cherry': {index}")
# 3. 리스트에서 특정 요소의 개수 세기
count = fruits.count("apple")
print(f"Count of 'apple': {count}")

# 4. 튜플 생성
colors = ("red", "green", "blue", "red", "yellow", "green", "purple")
# 5. 튜플에서 특정 요소의 인덱스 찾기
index = colors.index("green")
print(f"Index of 'green': {index}")
# 6. 튜플에서 특정 요소의 개수 세기
count = colors.count("red")
print(f"Count of 'red': {count}")

# 7. 문자열 생성
sentence = "Python is a versatile programming language."
# 8. 문자열에서 특정 문자의 인덱스 찾기
index = sentence.index("Python")
print(f"Index of 'Python': {index}")
# 9. 문자열에서 특정 문자의 개수 세기
count = sentence.count("a")
print(f"Count of 'a': {count}")

# %% slicing
'python'[1:5]
'python'[2:4]
'python'[0:3]
'python'[0:6]
'python'[0:len('python')]

season = ['월', '화', '수', '목']
season[1:2]
season[2:4]

season = ('봄', '여름', '가을', '겨울')
season[1:3]
season[2:4]

# %% 
'python'[-5:-1]
'python'[-4:-1]
'python'[-6:-3]
'python'[-6:-1]
'python'[-len('python'):-1]

# %%
'python'[1:-1]
'python'[0:-2]
'python'[2:-2]
'python'[-5:5]
'python'[-6:4]
'python'[-4:6]

# %%
'python'[-3:-6]
'python'[5:-1]
'python'[-3:0]

'python'[:5]
'python'[:-1]
'python'[1:]
'python'[-5:]

'python'[:]
('봄', '여름', '가을', '겨울')[:]

# %%
'python'[::2]
'python'[1::2]
'python'[1:5:2]
'python'[1:5:3]

'python'[:]
'python'[::]
'python'[::1]

# %%
'python'[5:0:-1]
'python'[-1:-7:-2]
'python'[-1:-7:-1]

'python'[::-1]

# %%
job = ["Software Engineer", "Web Developer", "Data Analyst"]
job[::-1]

name = ["John", "Bob", "Alice"]   
name[::-1]
name[::-1][0]
name[::-1][0][::-1]

# %%
sports = ['풋살', '족구', '비치사커', '야구', '농구', '배구']
sports[0:3] = ['축구']
print(sports)

sports = ['풋살', '족구', '비치사커', '야구', '농구', '배구']
sports[0:3] = '축구'
print(sports)

t = [1, 2, 3, 4, 5, 6]
t[1:3] = [30, 40]
t

t[1:3] = 30

sports = ['풋살', '족구', '비치사커', '야구', '농구', '배구']
sports[5] = ['핸드볼']
print(sports)

sports = ['풋살', '족구', '비치사커', '야구', '농구', '배구']
sports[5] = '핸드볼'
print(sports)

# %%
sports = ['풋살', '족구', '비치사커', '야구', '농구', '배구']
sports[1:3] = sports[4:6]
print(sports)

sports = ['풋살', '족구', '비치사커', '야구', '농구', '배구']
others = ['축구', '미식축구', '골프']
sports[1:4] = others[:2]
print(sports)

# %% 코딩 예제 04-10-seqslicing.py
# 1. 문자열 생성
text = "Python is a versatile programming language."
# 2. 문자열 슬라이싱을 사용하여 부분 문자열 참조
substring = text[7:18]
print("Substring:", substring)
# 3. 부분 문자열 변경
modified_text = text[:7] + "was " + text[10:]
print("Modified text:", modified_text)

# 4. 튜플 생성
colors = ("red", "green", "blue", "yellow", "purple")
# 5. 튜플 슬라이싱을 사용하여 일부 요소 참조
selected_colors = colors[1:4]
print("Selected colors:", selected_colors)

# 6. 리스트 생성
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# 7. 리스트 슬라이싱을 사용하여 일부 요소 참조
subset = numbers[2:7]
print("Subset of numbers:", subset)
# 8. 리스트 슬라이싱을 사용하여 요소 대입
numbers[3:6] = [11, 12, 13]
print("Updated numbers:", numbers)

# 9. 문자열 슬라이싱을 사용하여 역순 출력
reverse_text = text[::-1]
print("Reversed text:", reverse_text)
# 10. 리스트 슬라이싱과 반복을 사용하여 요소 복제
duplicated_numbers = numbers[:3] * 2
print("Duplicated numbers:", duplicated_numbers)

# %%
'java' + "python"

colors = ["red", "orange"]
others = ["yellow", "green"]
colors + others

season1 = ('봄', '여름')
season2 = ('가을', '겨울')
season1 + season2

# %% + *
'py' * 3
4 * "ja"

'python' * 0
'java' * -1

colors = ["blue", "purple"] * 2
colors

season4 = ('봄', '여름') * 2
season4

# %% 연결 대입 연산자 += 
colors = ["blue", "indigo"]
id(colors)
colors += ["violet"]
colors
id(colors)

s = 'py'
id(s)
s += 'thon'
s
id(s)

season3 = ('봄', '여름')
id(season3)
season3 += ('가을', '겨울')
season3
id(season3)

# %% 코딩 예제 04-11-seqoperator.py
# 1. 문자열 생성
sentence = "Python is a versatile programming language."
# 2. 문자열 슬라이싱을 사용하여 부분 문자열 참조
substring = sentence[7:18]
print("Substring:", substring)
# 3. 부분 문자열에 다른 문자열 추가
substring += " powerful"
print("Modified substring:", substring)

# 4. 문자열 연결
greeting = "Hello, "
name = "Alice"
message = greeting + name
print("Greeting message:", message)

# 5. 문자열 복제
stars = "*" * 10
print("Stars:", stars)

# 6. 리스트 생성
numbers = [1, 2, 3, 4, 5]
# 7. 부분 리스트에 다른 리스트 추가
subset = numbers[2:4]
subset += [6, 7]
print("Modified subset:", subset)
# 8. 리스트 연결
extended_numbers = numbers + [8, 9]
print("Extended numbers:", extended_numbers)
# 9. 리스트 반복
duplicated_numbers = numbers[:3] * 2
print("Duplicated numbers:", duplicated_numbers)
# 10. 리스트 슬라이싱을 사용하여 요소 대입
numbers[3:5] = [10, 11]
print("Updated numbers:", numbers)

# %% membership operator in
'Flat' in 'Flat is better than nested.'
'simple' in 'Flat is better than nested.'

'봄' in ('봄', '여름', '가을', '겨울')
'may' in ['may', 'september', 'august']

1 in range(5)
0 in range(1, 5)

d = {10: '십', 100: '백', 1000: '천'}
10 in d
'십' in d

'beautiful' not in 'Flat is better than nested.'
'봄봄' not in ('봄', '여름', '가을', '겨울')
'june' not in ['may', 'september', 'august']

# %% 코딩 예제 04-12-opin.py
# 1. 가족 구성원 목록을 튜플로 저장
family_members = ('Alice', 'Bob', 'Charlie')

# 2. 가족 구성원 중에 'Charlie'가 있는지 확인
search_name = 'Charlie'
if search_name in family_members:
    print(f"{search_name}은(는) 가족 구성원입니다.")
else:
    print(f"{search_name}은(는) 가족 구성원이 아닙니다.")

# 3. 가족의 지출 내역을 리스트로 저장
expenses = [('Alice', 50), ('Bob', 30), ('Charlie', 20)]

# 4. 'Bob'의 지출 내역 찾기
search_name = 'Bob'
for member, amount in expenses:
    if member == search_name:
        print(f"{search_name}의 지출 내역: ${amount}")

# %%
# 5. 지출 합계 계산
total_expense = sum(amount for _, amount in expenses)
print(f"\n총 지출: ${total_expense}")

# 6. 문자열로 가계부 요약 생성
expense_summary = '\n'.join([f"{member}: ${amount}" for member, amount in expenses])
print("\n가계부 요약:\n" + expense_summary)

# %% 대입과 복사
# 리스트의 얕은 복사
org_lst = ['사과', '귤', '배']
asmt_lst = org_lst
id(org_lst) == id(asmt_lst) 

org_lst.pop()
asmt_lst, org_lst

# 튜플의 얕은 복사
org_tpl = ('봄', '여름', '가을', '겨울')
asmt_tpl = org_tpl 
id(org_tpl) == id(asmt_tpl) 

# %% 리스트의 깊은 복사 1
org_lst = ['사과', '귤', '배']
cp_lst = org_lst[:]
id(org_lst) == id(cp_lst) 

org_lst.pop(2)
org_lst, cp_lst

# %% 리스트의 깊은 복사 2
org_lst = ['사과', '귤', '배']
cp_lst = org_lst.copy()
org_lst.pop(1)
org_lst, cp_lst

org_lst = ['사과', '귤', '배']
cp_lst = list(org_lst)
org_lst.insert(1, '감')
org_lst, cp_lst

# %% 튜플은 모두 얕은 복사
org_tpl = ('시', '분', '초')
asmt_tpl = org_tpl[:] 
asmt_tpl = tuple(org_tpl)
org_tpl is asmt_tpl 

####################################################################################
# %% 참고
# %% 코딩 예제
# 1. 문자열에서 특정 단어를 다른 단어로 대체하기
original_text = "안녕하세요, 세계! 안녕하세요, 세계!"
new_text = original_text.replace("안녕하세요", "Hello")
print(new_text)

# 2. 리스트의 요소들을 문자열로 합치기
words = ["사과", "바나나", "딸기"]
fruits_sentence = ", ".join(words)
print(fruits_sentence)

# 3. 문자열에서 특정 문자(예: 'a')의 개수 세기
sentence = "Hello, World!"
count_a = sentence.count("l")
print("문자 'l'의 개수:", count_a)

# 4. 특정 문자열이 문자열 내에서 어디에 있는지 찾기
search_text = "Python is great for programming"
position = search_text.find("great")
print("문자열 'great'의 위치:", position)

# 5. 문자열을 가운데 정렬하여 출력하기
text = "Python"
centered_text = text.center(20, '-')
print(centered_text)

# 6. 대문자를 소문자로 변환하기
text = "HELLO WORLD"
lowercase_text = text.lower()
print(lowercase_text)

# 7. 문자열의 양쪽 공백 제거하기
text_with_spaces = "   Hello, World!   "
trimmed_text = text_with_spaces.strip()
print(trimmed_text)

# 8. 문자열을 단어로 분할하기
sentence = "Python is an amazing programming language"
words_list = sentence.split()
print(words_list)

# 9. 문자열을 역순으로 출력하기
text = "Hello, World!"
reversed_text = text[::-1]
print(reversed_text)

# 10. 문자열을 대문자로 변환하기
text = "hello world"
uppercase_text = text.upper()
print(uppercase_text)

# %% 참고
# 문자열을 가운데 정렬하여 출력하기
text = "Python"
centered_text = text.center(20, '-')
print(centered_text)

# 대문자를 소문자로 변환하기
text = "HELLO WORLD"
lowercase_text = text.lower()
print(lowercase_text)

# 문자열을 대문자로 변환하기
text = "hello world"
uppercase_text = text.upper()
print(uppercase_text)

# 문자열의 양쪽 공백 제거하기
text_with_spaces = "   Hello, World!   "
trimmed_text = text_with_spaces.strip()
print(trimmed_text)

# %% end