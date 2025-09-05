# %% 10-01basictryexcept.py	잘못된 문자열을 정수로 변환 시 예외 처리 
try:
    data = int('3.67')
    a = [] # 미실행
    a[0] # 미실행, 실행된다면 이 문장에서도 예외 발생

except Exception as e:
    print(f'예외발생 유형: {type(e)}')
    print(f'예외발생 이유: {e}')

try:
    f = open('data.txt', 'r')
except Exception as e:
    print(f'예외발생 유형: {type(e)}')
    print(f'예외발생 이유: {e}')
