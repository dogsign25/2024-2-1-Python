# %% 코딩 예제 09-08numcompare.py
# 두 개의 숫자 입력
num1 = 60.8 
num2 = 50.8

# match case를 사용하여 대소 관계를 판단합니다.
def func_match(num1, num2):
    match (num1, num2):
        case (a, b) if a < b:
            return f"{num1}은 {num2}보다 작습니다."
        case (a, b) if num1 > num2:
            return f"{num1}은 {num2}보다 큼니다."
        case _:
            return f"{num1}과 {num2}은 같습니다."

# 결과를 출력합니다.
print(func_match(num1, num2))
