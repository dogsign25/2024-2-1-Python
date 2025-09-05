# %% 코딩 예제 09-01calculator.py
import operator

def calculate(num1, num2, operator_str):
    # 연산자를 선택하기 위해 연산자 문자열을 딕셔너리로 매핑
    operators = {
        '+': operator.add,
        '-': operator.sub,
        '*': operator.mul,
        '/': operator.truediv,
        '**': operator.pow
    }

    # 연산자 문자열이 딕셔너리에 있는지 확인하고 연산 수행
    if operator_str in operators:
        result = operators[operator_str](num1, num2)
        return result
    else:
        return "지원하지 않는 연산자"

if __name__ == '__main__':
    num1 = float(input("첫 번째 숫자 입력: "))
    operator_str = input("사용할 연산자 입력 (+, -, *, /, **): ")
    num2 = float(input("두 번째 숫자 입력: "))

    result = calculate(num1, num2, operator_str)

    if isinstance(result, float):
        print(f"결과: {float(result):.2f}")
    else:
        print(result)
