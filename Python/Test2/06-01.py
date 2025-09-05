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