# ==========================
# ====== 학습내용 점검 ======
# ==========================

# %% 7장 Checks Learning Contents 

# %% 1
import math
dir(math)

import random
dir(random)

import collections
dir(collections)

import numpy as np
dir(np)

import numpy as np
dir(np)

# %% 2
import math
print(math.e)

import math as m
print(m.e)

from math import e
print(e)

from math import e as a
print(a)

# %% 3
import random as rd
help(rd.randint)
help(rd.randrange)

import math
help(math.ceil)
help(math.floor)
help(math.prod)

math.ceil(3.5)
math.floor(7.8)
math.ceil(-3.5)
math.floor(-7.8)
math.prod([2, 3, 4], start=1)
math.prod([2, 3, 4], start=2)

# %% 4
import this
import this

import importlib as implib
implib.reload(this)

# %% 5
import numpy as np

aryA = np.arange(1, 5, 0.5)
aryB = np.arange(2, 6, 0.5)

print(aryA)
print(aryB)
print(aryA.ndim)
print(aryB.shape)
print(aryA + 1)
print(aryB * 2)
print(aryA + aryB)
print(aryB - aryA)

# %% 6
import numpy as np
import matplotlib.pyplot as plt

x = np.random.randint(low=1, high=11, size=50)
y = x + np.random.randint(1, 5, size=x.size)

plt.figure(figsize=(7, 4))

plt.scatter(x, y, marker='o', c='r', edgecolor='b')

plt.title('Scatter: $x$ versus $y$')
plt.xlabel('$x$')
plt.ylabel('$y$')
plt.show()

# =============================
# ====== 도전! 프로그래밍 ======
# =============================

# %% 7장 Challenge Programming

# %% 1 Challenge Programming ch07-cp01.py
import random

def roll_dice(num_sides, num_rolls):
    results = []
    
    for _ in range(num_rolls):
        result = random.choice(range(1, num_sides + 1))
        results.append(result)
    
    return results

if __name__ == "__main__":
    num_sides = int(input("주사위의 면 수를 입력하세요: "))
    num_rolls = int(input("던질 횟수를 입력하세요: "))

    if num_sides < 2:
        print("주사위는 최소 2면 이상이어야 합니다.")
    elif num_rolls < 1:
        print("적어도 한 번 이상 주사위를 던져야 합니다.")
    else:
        results = roll_dice(num_sides, num_rolls)
        print(f"{num_rolls}번 주사위를 던진 결과: {results}")

#%% 2 Challenge Programming ch09-cp02.py
#%% 2 Challenge Programming ch09-cp02.py
import random
import statistics
def generate_random_data(size, min_value, max_value):
    data = [random.uniform(min_value, max_value) for _ in range(size)]
    return data

def calculate_statistics(data):
    mean = statistics.mean(data)  # 평균 계산
    median = statistics.median(data)  # 중앙값 계산
    stdev = statistics.stdev(data)  # 표준편차 계산
    return mean, median, stdev

if __name__ == "__main__":
    size = int(input("난수 데이터 크기를 입력하세요: "))
    min_value = float(input("난수의 최소값을 입력하세요: "))
    max_value = float(input("난수의 최대값을 입력하세요: "))

    if size < 2:
        print("적어도 두 개 이상의 데이터가 필요합니다.")
    else:
        random_data = generate_random_data(size, min_value, max_value)
        mean, median, stdev = calculate_statistics(random_data)
        print(f"생성된 난수 데이터: {random_data}")
        print(f"평균: {mean:.2f}")
        print(f"중앙값: {median:.2f}")
        print(f"표준편차: {stdev:.2f}")

#%% 3 Challenge Programming ch09-cp03.py
import turtle as t            

colors = ['yellow', 'red', 'blue']

t.setup(500, 500) #초기 원도의 크기 조정
t.bgcolor('black')
rep = 200
t.speed(0) #최고 속도로 지정

for i in range(rep):
    t.color(colors[i % len(colors)])
    t.width(i/rep + 1)
    t.forward(i * 2)
    t.left(119)

# %% 4 Challenge Programming
# calculator.py
def calculate_discounted_price(original_price, discount_percent):
    discounted_price = original_price * (1 - discount_percent / 100)
    return discounted_price

def calculate_tax(price, tax_rate):
    tax_amount = price * (tax_rate / 100)
    return tax_amount

# main.py
from calculator import calculate_discounted_price, calculate_tax

# 할인된 가격 계산
original_price = 30000
discount_percent = 20
discounted_price = calculate_discounted_price(original_price, discount_percent)
print(f"원가격: {original_price}원")
print(f"할인율: {discount_percent}%")
print(f"할인된 가격: {discounted_price:.2f}원")
print()

# 세금 계산
price = 1880000
tax_rate = 9
tax_amount = calculate_tax(price, tax_rate)
print(f"소득: {price}원")
print(f"소득세율: {tax_rate}%")
print(f"소득세: {tax_amount:.2f}원")

#%% 5 Challenge Programming ch09-cp05.py
from collections import Counter

def find_most_frequent_words(text, num_words=10):
    # 텍스트를 소문자로 변환하여 대소문자 구분을 제거합니다.
    text = text.lower()
    
    # 단어 단위로 분할합니다.
    words = text.split()

    # 불필요한 구두점을 제거합니다.
    words = [word.strip('.,!?()[]{}-\'"') for word in words]

    # 빈 문자열을 제거합니다.
    words = [word for word in words if word]

    # 단어 빈도수를 계산합니다.
    word_counts = Counter(words)

    # 가장 빈번하게 등장하는 단어를 선택합니다.
    most_common_words = word_counts.most_common(num_words)

    return most_common_words

if __name__ == "__main__":
    sample_text = '''Python 3.12 is the latest stable release of the Python programming language, 
    with a mix of changes to the language and the standard library. 
    The library changes focus on cleaning up deprecated APIs, usability, and correctness.'''

    top_words = find_most_frequent_words(sample_text)
    
    print("가장 빈번하게 등장하는 단어 Top 10:")
    for word, count in top_words:
        print(f"{word}: {count}")

#%% 6 Challenge Programming ch09-cp06.py
import numpy as np
import matplotlib.pyplot as plt

linestyles = ['-', '--', '-.', ':']

x = np.linspace(-np.pi * 2, np.pi * 2, 720)
cos, sin = np.cos(x), np.sin(x)
#plt.plot(x, sin, ls=linestyles[3], label='sin')
#plt.plot(x, cos, ls=linestyles[1], label='cos')

plt.plot(x, sin, ls=':', label='sin')
plt.plot(x, cos, ls='--', label='cos')

plt.title("Graph of sin cos")
plt.xlabel('radians')
plt.ylabel('value')
plt.grid()
plt.legend()
plt.show()

# %% 참고
import numpy as np
import matplotlib.pyplot as plt

x = np.random.randint(low=1, high=11, size=50)
y = x + np.random.randint(1, 5, size=x.size)
data = np.column_stack((x, y))
fig, (ax1, ax2) = plt.subplots(nrows=1, ncols=2, figsize=(8, 4))
ax1.scatter(x=x, y=y, marker='o', c='r', edgecolor='b')
ax1.set_title('Scatter: $x$ versus $y$')
ax1.set_xlabel('$x$')
ax1.set_ylabel('$y$')

ax2.hist(data, bins=np.arange(data.min(), data.max()),
         label=('x', 'y'))
ax2.legend(loc=(0.65, 0.8))
ax2.set_title('Frequencies of $x$ and $y$')
ax2.yaxis.tick_right()
 
#%% EOF
