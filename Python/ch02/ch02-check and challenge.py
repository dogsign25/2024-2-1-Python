# ==========================
# ====== 학습내용 점검 ======
# ==========================

# %% checks learning contents

# 2
print('①', 0b11)
print('②', 0O10)
print('③', 0B10)
print('④', 0x11)
print('⑤', 0o16)
print('⑥', 0X1A)
 
# 3
a = input()  # 키보드 입력 자료 10
b = input('정수 입력 >> ') # 키보드 입력 자료 20
c = int(input()) # 키보드 입력 자료 30
d = float(input('실수 입력 >> ')) # 키보드 입력 자료 40

# 5-1
# print(3.4F) # 라

# 5-3
# print(b11) # 라

# 5-6
a, b = 5, 9
'{1} {0}'.format(a, b)
'{} {}'.format(2+3, 3*3)
'{1} {0}'.format(b, a)
'{0} {1}'.format(a, b)

# 5-8
print(bool(3))
print(bool(3.4))
print(bool(0))
print(bool(50))

# 5-9
a, b = 5, 9
f'{a} {b}'
f'{2+3} {a+4}'
f'{b-a+1} {b}'
f'{a} {b//a}'

# 5-10
print('가)', bool(None)) 
print('나)', frozenset({1, 2})) 
print('다)', hash([1, 2, 3]))
print('라)', float(3))

# =============================
# ====== 도전! 프로그래밍 ======
# =============================

# %% Challenge Programming

# %% Q1
# 마일 값 입력
mile_value = float(input("마일을 입력하세요 >> "))  

# 마일을 킬로미터로 변환
kilometer_value = mile_value * 1.60934  

print(f"{mile_value} 마일은 {kilometer_value} 킬로미터입니다.")

# %% Q2
# 갤런 값 입력
gallon_value = float(input("갤런을 입력하세요 >> "))  

# 갤런을 리터로 변환, 1 갤런은 3.78541 리터 
print(f"{gallon_value} 갤런은 {gallon_value * 3.78541:.2f} 리터입니다.")

# %% Q3
# 갤런 값 입력
hours = float(input("시간을 입력하세요 >> "))  

# 시간을 초로 변환 
print(f"{hours} 시간은 {hours * 60 * 60} 초입니다.")

# %% Q4
import math

# 변환할 도수 값 입력
degree_value = float(input("변환할 각도(degree) 값 입력 >> "))
radian_value = degree_value * (math.pi / 180)

# 결과 출력
print(f"{degree_value}도는 {radian_value:.2f} 라디안입니다.")

# %% Q5
PI = 3.141592

radius = 6378.1
circum1 = 40120
circum2 = 2 * 3.141592 * radius

print('알려진 지구 둘레:', circum1)
print('지구와 같은 원 둘레:', circum2)
print('차이: ', circum1 - circum2, '(km)')

# %% Q6
# 사전 생성
year_pl_dev = {'java': 1995, 'C': 1972, 'C++': 1985, 'python': 1990}

# 키 입력
key = input("키(언어 이름) 입력 >> ")

# 결과 출력
print(f"결과 >> {key}: {year_pl_dev[key]}")

# %% Q7
a = 1
print(f'{a:2d} {bin(a):>7s} {oct(a):>5s} {hex(a):>4s}')
a += 1
print(f'{a:2d} {bin(a):>7s} {oct(a):>5s} {hex(a):>4s}')
a += 1
print(f'{a:2d} {bin(a):>7s} {oct(a):>5s} {hex(a):>4s}')
a += 1
print(f'{a:2d} {bin(a):>7s} {oct(a):>5s} {hex(a):>4s}')
a += 1
print(f'{a:2d} {bin(a):>7s} {oct(a):>5s} {hex(a):>4s}')
a += 1
print(f'{a:2d} {bin(a):>7s} {oct(a):>5s} {hex(a):>4s}')
a += 1
print(f'{a:2d} {bin(a):>7s} {oct(a):>5s} {hex(a):>4s}')
a += 1
print(f'{a:2d} {bin(a):>7s} {oct(a):>5s} {hex(a):>4s}')
a += 1
print(f'{a:2d} {bin(a):>7s} {oct(a):>5s} {hex(a):>4s}')
a += 1
print(f'{a:2d} {bin(a):>7s} {oct(a):>5s} {hex(a):>4s}')

# %% Q8
str1 = input('첫 번째 16진수 실수 입력 >> ') # 예로 0xb 또는 1f.c
str2 = input('두 번째 16진수 실수 입력 >> ') # 예로 0xe.2 또는 1e.c
num1 = float.fromhex(str1)
num2 = float.fromhex(str2)

print(f'첫 번째 입력 값: {str1}, 10진수: {num1}')
print(f'두 번째 입력 값: {str2}, 10진수: {num2}')
print(f'합하기: {num1 + num2:.4f}')
print(f'빼 기: {num1 - num2:.4f}')
print(f'곱하기: {num1 * num2:.4f}')
print(f'나누기: {num1 / num2:.4f}')

# %% 종료
