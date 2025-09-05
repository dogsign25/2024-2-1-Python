# %% 7단원 모듈과 패키지

# %% 1절 모듈의 이해와 활용

# %%
import sys
dir(sys)

sys.path
sys.platform
sys.version
sys.version_info

# %%
import site

site.getsitepackages()
help(site.getsitepackages)

# %%
import sys
sys.stdlib_module_names
sys.builtin_module_names

sys.modules
sys.modules.keys()

import math
sys.modules['math']
import random
sys.modules['random']

import re
sys.modules['re']
sys.modules['itertools']
sys.modules['builtins']

# %% 추가 학습
'sys' in sys.stdlib_module_names
'sys' in sys.builtin_module_names

'random' in sys.stdlib_module_names
'random' in sys.builtin_module_names

# %% 모듈 hello.py
def hi():
    print('Hi, Python!')

msg = '파이썬, 재미있네요!'

# %%
import site
site.getsitepackages()

# %%
import hello
from hello import msg

hello.hi()
print(msg)

# %%
import sys
sys.path.append(r'D:\pycode\ch07')
sys.path

import hello
hello.hi()
hello.msg

# %%
dir(hello)
hello.__name__
hello.__file__

# %% hello2.py
def hi():
    print('Hi, Python!')

msg = '파이썬, 재미있네요!'

hi()
print(msg)

# %%
import hello2

# %% hello3.py
def hi():
    print('Hi, Python!')
    print(__name__)

msg = '파이썬, 재미있네요!'

if __name__ == '__main__':
    hi()
    print(msg)

# %%
import hello3
__name__

hello3.hi()

# %% 코딩 예제 todolist.py
def create_task(task_list, task_name):
    task_list.append(task_name)

def list_tasks(task_list):
    for index, task in enumerate(task_list, start=1):
        print(f"{index}. {task}")

tasks = []

# %% 코딩 예제 todomain.py
from todolist import create_task, list_tasks, tasks

# 할 일 목록 작업
create_task(tasks, "청소하기")
create_task(tasks, "식료품 쇼핑하기")
create_task(tasks, "운동하기")

print("할 일 목록:")
list_tasks(tasks)

# %% 모듈화 코드 1

# %% filemod.py 
menu = ['Open File...', 'Open Folder...', 'Save']

def open_file():
    print(f'개발 중: {menu[0]}')

def open_folder():
    print(f'개발 중: {menu[1]}')

def save():
    print(f'개발 중: {menu[2]}')    

if __name__ == '__main__':
    print(f'File 메뉴: {menu}')
    open_file()
    open_folder()
    save()

# %% editmod.py
menu = ['Copy', 'Paste']

def copy():
    print(f'개발 중: {menu[0]}')

def paste():
    print(f'개발 중: {menu[1]}')

if __name__ == '__main__':
    print(f'Edit 메뉴: {menu}')
    copy()
    paste()

# %% maineditor.py
import filemod as fm
import editmod as em

print('편집기 개발 중')
print()

print(f'File 메뉴: {fm.menu}')
fm.open_file()
fm.open_folder()
fm.save()
print()

print(f'Edit 메뉴: {em.menu}')
em.copy()
em.paste()
print()

print('편집기 main 종료')

# %% 2절 패키지

# %% 
import sys
sys.path
sys.path.append(r'D:\pycode\ch07')
sys.path

# %% 모듈 파일 myai\ai.py
def getAI():
    print(msg)

msg = '저는 인공지능 모듈입니다.'

# %% 모듈 파일 myai\gpt.py
def getGPT():
    print(msg)

msg = '저는 생성형 모델 인공지능 모듈입니다.'

# %% 모듈 파일 myai\ml\machine.py
def getML():
    print(msg)

msg = '저는 머신러닝 모듈입니다.'

# %% 모듈 파일 myai\nn\neural.py
def getANN():
    print(msg)

msg = '저는 뉴럴네트웍 모듈입니다.'

# %%
import sys
# sys.path.append(r'D:\(1 Drive)\m365\OneDrive - 동양미래대학\10. 개인집필\2022 NEW 파이썬 집필\VS pycode\ch07')
sys.path.append(r'D:\pycode\ch07')
sys.path

# %% 패키지의 모듈 ai 임포트
import myai.ai

dir(myai.ai)

myai.ai.__file__
myai.ai.__name__
myai.ai.__package__

import myai.ai
myai.ai.getAI()

import myai.gpt
myai.gpt.getGPT()

import myai.ai, myai.gpt
myai.ai.msg
myai.gpt.msg

# %% 다음 import 문장은 가능
import myai

# 다음이 오류: 새로 쉴을 열어 테스트
myai.ai.getAI()
myai.ai.msg

# %%
#패키지의 모듈 machine 임포트
from myai.ml import machine
machine.getML()

#패키지의 모듈 neural의 함수 getANN 임포트
from myai.nn.neural import getANN
getANN()

# %% collections
import collections

dir(collections)

help(collections.Counter)

# %% 
from collections import Counter

# 리스트를 이용한 Counter 객체 생성
lst = [1, 2, 3, 1, 2, 1, 1, 3, 4, 5]
dgt_counter = Counter(lst)
dgt_counter

# 요소 1의 개수 확인
count_of_ones = dgt_counter[1]
print(f"요소 1의 개수: {count_of_ones}")

# 가장 많이 등장하는 요소와 개수
most_common_element = dgt_counter.most_common(1)
print(f"가장 많이 등장하는 요소와 개수: {most_common_element}")

# 상위 2개 요소와 개수
top_two_elements = dgt_counter.most_common(2)
print(f"상위 2개 요소와 개수: {top_two_elements}")

# %% 코딩 예제 07-06strcounter.py 문자열을 이용한 Counter 객체 생성
from collections import Counter

s = "numpy scipy python programming"
counter = Counter(s)

# 요소 'a'의 개수 확인
count_p = counter['p']
print(f"요소 'a'의 개수: {count_p}")

# 최다 출현 상위 5개 출력
for i, item in enumerate(counter.most_common(5)):
    print(f"{i+1}등 {item[0]}: {item[1]} ")

# %%
import collections as c
lst = [1, 2, 3, 1, 2, 1, 1, 3, 4, 5]
dgt_counter = c.Counter(lst)

# %%
dir(Counter)

# %% 3절 

# %% 거북이 기초
import turtle as t
t.shape('turtle')

t.forward(100)
t.right(90)
t.goto(100, -100)

# %% 코딩 예제 07-07basicturtle.py	거북이로 삼각형과 사각형 그리기
import turtle as t
t.shape('turtle')

#삼각형 그리기
t.forward(100)
t.left(120)
t.forward(100)
t.left(120)
t.forward(100)
t.left(120)

#사각형 그리기
t.pencolor("blue")
for _ in range(4):
    t.left(90)
    t.forward(150)
    
#삼각형 그리기
t.pencolor("green")
t.goto(100, -100)
t.goto(-100, -100)
t.home()

# %% setup(), home(), shape()
import turtle as t
t.shape('classic')
t.setup(500, 400) #초기 원도의 크기 조정
t.speed(1) #1에서 10까지 거북이 속도 증가, 0이면 최고속
t.home() #기본(classic 모양) 모양으로 (0,0)에 위치
t.write('좌표 (0, 0)') #글씨 쓰기

t.clear() #필요하면 윈도 모두 지우기

# %% 코딩 예제 07-08drawcircle.py	원도 중앙에 색상이 있는 원 그리기
import turtle as t

t.setup(400, 300) #초기 원도의 크기 조정
t.speed(1) #1에서 10까지 거북이 속도 증가, 0이면 최고속

t.pu() #이동에 선이 그려지지 않도록  
t.goto(0, -100) #이동

t.pd() #이동에 선이 그려지도록
t.hideturtle() #거북이는 보이지 않도록
t.fillcolor('aqua') #내부 칠할 색 지정
t.begin_fill() #칠하기 시작
t.circle(100) #원 그리기
t.end_fill() #칠하기 종료

# %% 코딩 예제 07-09drawpolygon.py	함수 정의로 다각형 그리기
import turtle as t

#색상 리스트
cols = ['red', 'blue', 'green', 'purple', 'magenta', 'black',
        'gray', 'yellow', 'cyan', 'orange', 'aqua']

def drawpolygon(n, size):
    ''' 한 변의 길이가 size인 n각형 그리기 '''
    for i in range(n):
        t.pencolor(cols[i % len(cols)]) #펜 색상 지정 
        t.forward(size) #선 그리기
        t.left(360/n) #각도 수정

t.setup(500, 400) #초기 원도의 크기 조정
t.speed(3) #1에서 10까지 거북이 속도 증가, 0이면 최고속

t.pu() #이동에 선이 그려지지 않도록  
t.goto(-50, -170) #처음 위치로 이동
    
t.pd() #다갹형을 그리기 위해 꼬리를 내리고 
#한 변의 길이가 100인 다각형 그리기 
for i in range(3, 12):
    drawpolygon(i, 100) #함수 호출   

# %% 설치
# pip install numpy matplotlib

# pip install numpy

# pip install matplotlib    

# %% 모듈 numpy 사용   
import numpy as np
data = np.array([1, 2, 3, 4, 5])
data
print(data)
data.shape
data.ndim

# %%
lst = [[1, 2, 3], [4, 5, 6], [6, 8, 9]]
mat = np.array(lst)
mat.shape
mat.ndim

mat
print(mat)

# %% 코딩 예제 07-10arrayop.py	1차원 배열의 사칙 연산
import numpy as np

aryA = np.array([3, 6, 9, 12, 15])
aryB = np.array([2, 3, 4, 5, 6])

print(aryA + aryB)
print(aryA - aryB)
print(aryA * aryB)
print(aryA / aryB)

lstA = list(aryA)
lstB = list(aryB)
print(lstA + lstB)
print(lstA * 2)

# %% 코딩 예제 07-11matrixop.py	2차원 행렬의 사칙 연산과 함수 matmult()
import numpy as np

data1 = [[1, 2, 3, 4, 5], [7, 8, 9, 10, 11]]
data2 = [[1, 2, 3, 4, 5], [1, 2, 3, 4, 5]]
mA = np.array(data1)
mB = np.array(data2)

print('각각의 2차원 행렬 출력: ')
print(mA); print(mB); print()
print('행렬 합 출력: ')
print(mA + mB)
print('행렬 차 출력: ')
print(mA - mB)
print('행렬 곱 출력: ')
print(mA * mB)
print('행렬 나누기 출력: ')
print(mA / mB)
print()

mA = np.array([[1, 2, 3], [3, 2, 1]])
mB = np.array([[1, 2], [3, 4], [3, 1]])

print('각각의 2차원 행렬 출력: ')
print(mA); print(mB); print()
print('mA.dot(mB) 행렬 출력: ')
print(mA.dot(mB)) #수학의 행렬 곱 수행
print('np.matmul(mA, mB) 행렬 출력: ')
print(np.matmul(mA, mB)) #수학의 행렬 곱 수행

# %% 모듈 matplotlib로 그래프 그리기
import matplotlib.pyplot as plt

plt.plot()
plt.show()

# %%
import numpy as np

np.arange(1, 21, 0.1)

# %%
import numpy as np
import matplotlib.pyplot as plt

y = np.arange(1, 21, 0.1)
plt.plot(y)
plt.show()

# %% 코딩 예제 07-12plot.py
import matplotlib.pyplot as plt
 
plt.plot([2, 4, 6, 8], [8, 10, 3, 6])
plt.show()

# %% 코딩 예제 07-13plotbarh.py 가로 막대 그래프 그리기
import matplotlib.pyplot as plt

objects = ('Python', 'Java', 'C++', 'C#', 'C', 'Kotlin')
performance = [10, 8, 6, 4, 7, 2]

plt.barh(objects, performance, height=0.5, color='yellow') # 가로 막대 그리기

plt.title('Programming language usage') # 제목
plt.xlabel('Usage') # x축 레이블
plt.ylabel('Programming language') # y축 레이블
plt.show()

# %%
import numpy as np
import matplotlib.pyplot as plt

data1 = np.random.randn(100).cumsum() # 누적 값
data2 = np.random.randn(100)

plt.plot(figsize=(5, 2.7))
plt.plot(data1 + 40, color='blue', linewidth=3, linestyle=':')
plt.plot(np.cumsum(data2), 'm:', linewidth=2) # 누적 값
plt.scatter(data1*10, data2*10, c='cyan') # 산점도 그리기

# %% 코딩 예제 07-13plotbarh.py	
import matplotlib.pyplot as plt

objects = ('Python', 'Java', 'C++', 'C#', 'C', 'Kotlin')
performance = [10, 8, 6, 4, 7, 2]

plt.title('Programming language usage') #제목
plt.xlabel('Usage') #x축 레이블
plt.ylabel('Programming language') #y축 레이블
plt.barh(objects, performance, height=0.5, color='yellow') #가로바 그리기
plt.show()

# %%
import numpy as np

arr = np.random.randn(5) # 표준 정규분포 난수 5개 
arr
arr_cs = np.cumsum(arr)  # 누적 값
arr_cs

arr[0] == arr_cs[0]
arr[0] + arr[1] == arr_cs[1]
arr[0] + arr[1] + arr[2] == arr_cs[2]

# %% 코딩 예제 07-14cumsumscatter.py
import numpy as np
import matplotlib.pyplot as plt

data1 = np.random.randn(100).cumsum() # 누적 값
data2 = np.random.randn(100)

plt.plot(figsize=(5, 2.7))
plt.plot(data1 + 40, color='blue', linewidth=3, linestyle=':')
plt.plot(np.cumsum(data2), 'm:', linewidth=2) # 누적 값
plt.scatter(data1*10, data2*10, c='cyan') # 산점도 그리기

# %%
