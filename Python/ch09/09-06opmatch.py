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
