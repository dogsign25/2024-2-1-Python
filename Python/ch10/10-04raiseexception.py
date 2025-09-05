# %% 10-04raiseexception.py	직접 예외를 발생시켜 예외 처리
import math

try:
    n = int(input('양의 정수 입력 > '))
    if n <= 0: 
        raise Exception('양의 정수를 입력하세요.')
        
except ValueError as exp:
    print(f'예외발생 유형: {type(exp)}')
    print(f'예외발생 이유: {exp}')
    print('입력한 값이 정수가 아닙니다.')    

except Exception as exp:
    print(f'예외발생 유형: {type(exp)}')
    print(f'예외발생 이유: {exp}')
    print('입력한 값이 양의 정수가 아닙니다.')    
    
else:
    print(f'{n}! = {math.factorial(n)}')
    
finally:
    print(' 프로그램 종료! '.center(30, '*'))
