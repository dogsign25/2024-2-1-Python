# ==========================
# ====== 학습내용 점검 ======
# ==========================

# %% 8장 Checks Learning Contents 

# %% 1
# 1부터 10까지의 정수
# 1부터 10까지의 3의 배수
# 문자열 *이 1개부터 5개까지 목록
# 1부터 10까지 2진수 문자열, format(i, 'b') 사용
# 1부터 10까지 8진수 문자열, format(i, 'o') 사용
# 1부터 10까지 16진수 문자열, format(i, 'x') 사용

[i for i in range(1, 11)]
[i for i in range(1, 11) if i%3 == 0]
['*'*i for i in range(1, 6)]
[format(i, 'b') for i in range(1, 11)]
[format(i, 'o') for i in range(1, 11)]
[format(i, 'x') for i in range(1, 11)]

# %% 2
s = 'abcde'
base = ord('a') - 1

dt1 = {c: ord(c) - base for c in s}
print(dt1)

dt2 = {k: k*2 for k in dt1.keys()}
print(dt2)

dt3 = {v: str(v+1) for v in dt1.values()}
print(dt3)

dt4 = {k: v*2 for (k, v) in dt1.items()}
print(dt4)

dt5 = [k for k in dt1]
print(dt5)

dt6 = {k for k in dt1.values()}
print(dt6)

# %% 3
[[] for i in range(3)]
[[i, i+2] for i in range(3)]
[[i*3] for i in range(3)]

[[i, j] for i in range(2) for j in range(3)]
[[col*_ for col in range(1, 3)] for _ in range(1, 3)]
{i: pow(i, 2) for i in range(1, 4) if i % 2 == 0}

# %% 4
list(map(lambda x, y: x*y, range(2, 5), range(3, 6)))
tuple(map(int, ['10', '10', '10'], [2, 8, 16]))
list(map(float, '100 4.5 20'.split()))
set(map(int, '20 30 20'.split()))
list(filter(lambda x: len(x) >= 2, ['java', 'go', 'c']))
list(filter(lambda x: x%3 == 2, range(10)))

# %% 5
def generator_a():
   num = 1
   while True:
       yield num

print(next(generator_a()))

def generator_x():
   num = 1
   while num < 5:
       if num % 2 == 0:
           yield num
       num += 1

print(next(generator_x()))

g1 = (pow(i, 2) for i in range(1, 5))
for i in g1:
    print(i)

g2 = (i for i in range(1, 10) if i%4 == 0)
next(g2)
for i in g2:
    print(i)

# %% 6
hasattr(range, '__iter__')
hasattr(str, '__iter__')
hasattr(list, '__iter__')
hasattr(tuple, '__iter__')
hasattr(dict, '__iter__')
hasattr(set, '__iter__')

hasattr(range, '__next__')
hasattr(str, '__next__')
hasattr(list, '__next__')
hasattr(tuple, '__next__')
hasattr(dict, '__next__')
hasattr(set, '__next__')

hasattr(iter(range(3)), '__next__')
hasattr(iter('str'), '__next__')
hasattr(iter([1, 2, 3]), '__next__')

# =============================
# ====== 도전! 프로그래밍 ======
# =============================

# %% 7장 Challenge Programming

# %% 1 Challenge Programming 
# 피보나츠 제너레이터
def fibonacci(nums):
    x, y = 0, 1
    for _ in range(nums):
        x, y = y, x+y
        yield x

for i in fibonacci(10):
    print(i, end=' ')

# %% 2 Challenge Programming 
def calculate_word_lengths(text):
    words = text.split()  # 입력된 텍스트를 공백으로 분리하여 단어 목록 생성
    return list(map(len, words))  # 각 단어의 길이를 계산하여 리스트로 반환

input_text = input("문자열을 입력하세요: ")
word_lengths = calculate_word_lengths(input_text)

print("각 단어의 길이:")
for word, length in zip(input_text.split(), word_lengths):
    print(f"{word}: {length} 글자")

# %% 3 Challenge Programming ch09-cp02.py
input_numbers = input("정수 리스트를 입력하세요 (공백으로 구분): ")
numbers = list(map(int, input_numbers.split()))

positive_squares = [x ** 2 for x in filter(lambda x: x > 0, numbers)]

if positive_squares:
    print("양수의 제곱값:")
    print(positive_squares)
else:
    print("입력된 숫자 중에 양수가 없거나 0보다 작은 수가 있습니다.")

# %% 4 Challenge Programming
def sum_of_odd_numbers():
    numbers = []
    while True:
        try:
            num = int(input("숫자를 입력하세요 (0 입력 시 종료): "))
            if num == 0:
                break
            numbers.append(num)
        except ValueError:
            print("올바른 숫자를 입력하세요.")

    odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))
    return sum(odd_numbers)

odd_sum = sum_of_odd_numbers()

if odd_sum:
    print("홀수 숫자들의 합:", odd_sum)
else:
    print("홀수 숫자가 없거나 입력이 없습니다.")

# %% 5 Challenge Programming ch09-cp05.py
def show_expenses(expenses):
    print("\n여행 가계부:")
    [print(f"{i + 1}. {item[0]}: {item[1]:.2f} 원") for i, item in enumerate(expenses)]
    total = sum(item[1] for item in expenses)
    print(f"전체 비용: {total} 원\n")

trip_expenses = []

while True:
    print("1. 비용 추가")
    print("2. 여행 가계부 보기")
    print("3. 종료")
    choice = input("선택: ")

    if choice == '1':
        expense = input("비용 내용과 금액 (예: '식사 5000'): ")
        description, amount = expense.split()
        trip_expenses.append((description, float(amount)))
    elif choice == '2':
        show_expenses(trip_expenses)
    elif choice == '3':
        break
    else:
        print("잘못된 선택입니다. 다시 시도하세요.")

# %% 6 Challenge Programming ch09-cp06.py
# 소수 제너레이터
def prime_generator(limit):
    for num in range(2, limit + 1):
        is_prime = True
        for divisor in range(2, int(num**0.5) + 1):
            if num % divisor == 0:
                is_prime = False
                break
        if is_prime:
            yield num

limit = int(input("최대 소수를 찾을 범위를 입력하세요: "))
primes = prime_generator(limit)

print(f"{limit} 이하의 소수:")
for prime in primes:
    print(prime, end=' ')

# %% 참고 코드
import time
import random

def sensor_data_generator(sensor_id, duration, interval):
    start_time = time.time()
    end_time = start_time + duration

    while time.time() <= end_time:
        timestamp = time.time()
        value = random.uniform(0, 100)  # 랜덤한 센서 값을 생성
        yield (sensor_id, timestamp, value)
        time.sleep(interval)

sensor_id = 1
duration = 10  # 측정 시간 (초)
interval = 1  # 데이터 생성 간격 (초)

for data in sensor_data_generator(sensor_id, duration, interval):
    print(f"센서 {data[0]} - 시간: {data[1]}, 값: {data[2]:.2f}")  

#%% EOF
