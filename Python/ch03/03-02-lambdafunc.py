# 람다 함수 정의와 저장
add1 = lambda x: x + 1
add2 = lambda x, y: x + y
mult2 = lambda x, y: x * y

# 람다 함수 호출
a, b = 10, 5
print(f'{a} + {1} -> {add1(a)}')
print(f'{a} + {b} -> {add2(a, b)}')
print(f'{a} * {b} -> {mult2(a, b)}')
