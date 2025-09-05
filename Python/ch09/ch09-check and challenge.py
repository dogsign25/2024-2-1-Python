# ==========================
# ====== 학습내용 점검 ======
# ==========================

# %% 학습내용 점검(Checks Learning Contents)

# %% #1
import operator

iops= [op for op in dir(operator) if op[0] == 'i']

print(iops) # i로 시작하는 함수 목록 출력
exec('help(operator.' + iops[0] + ')')

# %%
def iadd(a, b):
    "Same as a += b."
    a += b
    return a

# %%
from operator import iadd

a = 10
iadd(a, 20)
print(a)

a = 10
a += 20
print(a)

a = 10
print(iadd(a, 20))
# 변수 a에는 반영이 안됨

# %% #2

# 2-1
d = dict()
d['lang'].append('go')
d['os'].append('windows')
d['lang'].append('kotlin')
d['lang'].append('c#')

for i in d.items():
    print(i)

# %%
from collections import defaultdict

d = defaultdict( list )
d['lang'].append('go')
d['os'].append('windows')
d['lang'].append('kotlin')
d['lang'].append('c#')

for i in d.items():
    print(i)

# %% #3
import random as rd

rd.random()
rd.randint(1, 5)
rd.randint(1, 10)
rd.randrange(5)
rd.randrange(1, 5)
rd.randrange(1, 10, 3)
rd.uniform(1, 3)
rd.sample(range(1, 7), 3)
rd.sample([1, 2, 3, 4, 5], 3)
rd.choice(range(5))
rd.choice([1, 2, 3, 4])
rd.choices([1, 2, 3, 4, 5], weights=[0.1, 0.2, 0.3, 0.2, 0.2], k=3)
rd.choices([1, 2, 3, 4, 5], k=3)
a = [1, 2, 3, 4]
rd.shuffle(a)
print(a)

# %%
from numpy import random as nprd

nprd.rand()
nprd.rand(3, 4)
nprd.random()
nprd.random((2, 3))
nprd.randint(2)
nprd.randint(1, 5, (2, 3))
nprd.uniform()
nprd.uniform((2, 3))
nprd.uniform(0.5, 3, (2, 3))
nprd.randn()
nprd.randn(3, 4)
nprd.normal()
nprd.normal((2, 3))
nprd.normal(0, 2, (2, 3))
nprd.choice(range(10), (2, 3))
nprd.choice(range(10), 5, False)

help(nprd.normal)
# %% # 5

# %% # 5-1
status_code = 200
match status_code:
    case 300:
        print(f"Code: {status_code}")
    case 400:
        print("The response is 400")
    case _:
        print("No pattern matches the response status !")

# %% # 5-2
values = [1, [2.3, 5.6], {'대한민국': '서울'}]

for value in values:
    match value:
        case 1 as x:
            print(f"{x}")
        case (x, y):
            print(f"{x} {y}")
        case '대한민국' as country:
            print(f"{country['대한민국']}")
        case _:
            print(f"No match")

# %% # 5-3
def inputdata(data):
    match data:
        case ["Hello", *other]:
            print(f"First letter is 'Hello' and "
                  f"Others are {other}")
        case [*word, "Welcome"]:
            print(f"Last word is 'Welcome' and the words "
                  f"before is {word}")
        case _:
            print("Yohoho")
 
inputdata(["Hello", "match"])
inputdata(["Hey", "match", "Welcome"])

# %% # 5-4
values = [[10, 20], [40, 30], [5, 5]]

for value in values:
    match value:
        case (x, y) if x > y:
            print(f"{x} > {y}")
        case (x, y) if x <= y:
            print(f"{x} <= {y}")

# %% # 6 type hint
# %% # 6-1
name: str = 'John'
print(name)

# %% # 6-2
def say_hi(name: str) -> str:
    return f'Hi {name}'

greeting = say_hi('John')
print(greeting)

# %% # 6-3
from typing import Union

def add(x: Union[int, float], y: Union[int, float]) -> Union[int, float]:
    return x + y

print(add(3, 4.5))

# %% # 6-4
def mul(x: int | float, y: int | float) -> int | float:
    return x * y

print(mul(3, 4.5))

# =============================
# ====== 도전! 프로그래밍 ======
# =============================

# %% 도전 프로그래밍(Challenge Programming)

# %% #1 CP
import numpy as np
import operator as op

a = np.arange(1, 3).reshape(2,1)
b = np.arange(1, 3).reshape(1,2)

print('행렬 a: ')
print(a)
print('행렬 b: ')
print(b)
print()

print('op.matmul(a, b): ')
print(op.matmul(a, b))

print('np.matmul(a, b):')
print(np.matmul(a, b))

print('a @ b : ')
print(a @ b)

# %% #2 CP
from collections import defaultdict

# 가계부를 나타내는 defaultdict 생성
expenses = defaultdict(int)

def record_expense(category, amount):
    """카테고리별 지출을 기록하는 함수"""
    expenses[category] += amount

def total_expenses():
    """카테고리별 지출을 합산하여 반환하는 함수"""
    total = sum(expenses.values())
    return total

while True:
    user_input = input("카테고리와 금액을 입력하세요 (빈 문자열로 종료): ")
    if not user_input:
        break

    parts = user_input.split()
    if len(parts) != 2:
        print("잘못된 입력 형식입니다. 다시 입력하세요.")
        continue

    category, amount_str = parts
    try:
        amount = int(amount_str)
        record_expense(category, amount)
    except ValueError:
        print("유효하지 않은 금액 형식입니다. 다시 입력하세요.")

# 카테고리별 지출 합계 출력
for category, amount in expenses.items():
    print(f"{category}: {amount} 원")

# 전체 지출 합계 출력
print(f"전체 지출 합계: {total_expenses()} 원")

# %% #3 CP
import numpy as np

def generate_lotto_numbers():
    """로또 번호를 생성하는 함수"""
    numbers = np.arange(1, 46)
    lotto_numbers = np.random.choice(numbers, size=6, replace=False)
    lotto_numbers.sort()
    return lotto_numbers

def generate_winning_numbers():
    """당첨 번호를 생성하는 함수"""
    numbers = np.arange(1, 46)
    winning_numbers = np.random.choice(numbers, size=6, replace=False)
    winning_numbers.sort()
    return winning_numbers

def check_lotto_result(simulated_numbers, winning_numbers):
    """로또 번호와 당첨 번호를 비교하여 등수 확인"""
    match_set = set(simulated_numbers).intersection(winning_numbers)
    match_count = len(match_set)

    if match_count == 6:
        return "1등", match_set
    elif match_count == 5:
        return "2등", match_set
    elif match_count == 4:
        return "3등", match_set
    elif match_count == 3:
        return "4등", match_set
    else:
        return "꽝", match_set

def simulate_lotto_drawing(simulation_count, winning_numbers):
    """로또 번호 시뮬레이션을 수행하는 함수"""
    results = []

    for _ in range(simulation_count):
        lotto_numbers = generate_lotto_numbers()
        result, match_set = check_lotto_result(lotto_numbers, winning_numbers)
        results.append((lotto_numbers, result, match_set))

    return results

def main():
    winning_numbers = generate_winning_numbers()
    print("당첨 번호:", winning_numbers)

    simulation_count = int(input("로또 시뮬레이션 횟수를 입력하세요: "))

    if simulation_count <= 0:
        print("유효한 횟수를 입력하세요.")
        return

    lotto_results = simulate_lotto_drawing(simulation_count, winning_numbers)

    print("로또 시뮬레이션 결과:")
    for i, (numbers, result, match_set) in enumerate(lotto_results, start=1):
        print(f"시뮬레이션 {i}: 번호 {numbers} - {result}", sorted(match_set) if len(match_set) >= 1 else '없음')

if __name__ == "__main__":
    main()

# %% #4 CP
def file_handle(command):
    match command.split():
        case ['show']:
            print('List all files and directories: ')
            # code to list files
        case ['remove' | 'delete', *files] if '--ask' in files:
            del_files = [f for f in files if len(f.split('.'))>1]
            print('Please confirm: Removing files: {}'.format(del_files))
            # code to accept user input, then remove files
        case ['remove' | 'delete', *files]:
            print('Removing files: {}'.format(files))
            # code to remove files
        case _:
            print('Command not recognized')

file_handle('remove --ask file1.txt file2.jpg file3.pdf')
file_handle('remove file1.txt file2.jpg file3.pdf')
file_handle('delete --ask file1.txt file2.jpg file3.pdf')
file_handle('delete file1.txt file2.jpg file3.pdf')
file_handle('show')
file_handle('edit')

# %% #5 CP
def organize_travel_schedule(schedule_dict: dict) -> None :
    """하루 일정을 날짜별로 정리하여 출력하는 함수"""
    print("하루 일정:")
    for date, plans in schedule_dict.items():
        print(f"{date}: {plans}")

def main():
    travel_schedule : dict[str, str] = {}
    while True:
        date = input("일정 날짜를 입력하세요 (yyyy-mm-dd): ")
        if not date:
            break

        plans = input("일정을 입력하세요 (쉼표로 구분): ").split(",")
        travel_schedule[date] = plans

    organize_travel_schedule(travel_schedule)

if __name__ == "__main__":
    main()

# %% 