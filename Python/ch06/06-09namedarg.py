# %% 코딩 예제 06-09namedarg.py
# 사전 압축 풀기 연산자 **a를 파이썬 내장 함수에 활용하는 예시
# **kwargs라는 사전 형식 키워드 인자
def print_info(**kwargs): 
    for kw, arg in kwargs.items(): # kwargs 딕셔너리를 순회하며
        print(kw, ': ', arg, sep='') # 각 키와 값 쌍을 출력

info = {"name": "Alice", "age": 20, "hobby": "reading"} 
print_info(**info) 

# add라는 이름의 함수를 정의
def add(x, y): # x와 y라는 매개변수
    return x + y # x와 y의 합을 반환

# numbers라는 이름의 딕셔너리를 정의
# 키와 값의 쌍으로 x와 y를 저장, 반드시 키는 x, y로 해야 함
numbers = {"x": 10, "y": 20} 
# add 함수를 호출하고, numbers 딕셔너리를 **로 언패킹하여 키워드 인자로 전달
result = add(**numbers) 
print(result) 
