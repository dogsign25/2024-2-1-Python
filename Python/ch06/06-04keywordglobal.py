# %% 코딩 예제 06-04keywordglobal.py 키워드 global
def addone():
    '''명시적으로 변수를 전역변수로 지정'''
    global i # i를 명시적으로 전역 변수로 인식
    print(f'\t함수 addone() 내부, 전역 변수 i 읽기: i + 1: {i + 1}') 
    i += 1 # 전역 변수 i 수정
    
i = 20 # 전역 변수
print(f'함수 addone() 호출 이전: i = {i}')
addone() 
print(f'함수 addone() 호출 이후: i = {i}')
