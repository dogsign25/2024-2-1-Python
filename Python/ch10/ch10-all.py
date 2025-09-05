# %% 10장

# %% 1절

# %% 구문 오류 
for i range(3):
 
# %% 예외 발생 
3.4 / 0

# %% 예외 발생 
n = int('3,000')

# %% 예외 발생 
import module

# %% 예외 처리
try:
    10 / 0
except:
    pass

# %% 예외 처리
try:
    10 / 0
except:
    print('예외가 발생했습니다.')

# %% 예외 처리 
try:
    10 / 0
except AssertionError as err:
    print(err)
else:
    print('예외가 발생하지 않음')

# %% 예외 처리
try:
    10 / 0
except Exception as e:
    print(f'예외발생 유형: {type(e)}')
    print(f'예외발생 이유: {e}')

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

# %% 예외 IndexError 처리
try:
    print([1, 2, 3][4])
except IndexError as e:
    print(f'예외발생 유형: {type(e)}')
    print(f'예외발생 이유: {e}')

# %% 예외 KeyError 처리
try:
    print({'name':'python', 'year':1991, 'developer':'귀도'}['owner'])
except KeyError as e:
    print(f'예외발생 유형: {type(e)}')
    print(f'예외발생 이유: {e}')

# %% 예외 LookupError 처리
try:
    print({'name':'python', 'year':1991, 'developer':'귀도'}['owner'])
except LookupError as e:
    print(f'예외발생 유형: {type(e)}')
    print(f'예외발생 이유: {e}')

# %%
try:
    # print('python'[0])
    print('python'[6])
except IndexError as e:
    print('예외발생 이름: {}'.format(type(e)))
    print('예외발생 이유: {}'.format(e))
else:
    print('예외 없이 잘 실행되었습니다.')
finally:
    print('예외처리가 잘 되는군요!')

# %% 10-02tryexceptelsefinally.py IndexError 예외 처리
lst = ['C/C++', 'java', 'c#', 'python']

try:
    print(lst[4])
#   print(lst[0])

except Exception as e:
    print(f'예외발생 유형: {type(e)}')
    print(f'예외발생 이유: {e}')

else:
    print('예외 없이 잘 실행되었습니다.')

finally:
    print('예외처리가 잘 되는군요!')

# %% 여러 예외 처리 구현
try:
    x = int(input('정수 입력 > '))
    y = int(input('정수 입력 > '))
    print(f'{x} × {y} = {x * y}')
    print(f'{x} ÷ {y} = {x / y}')

except ZeroDivisionError as exp:
    print('except ZeroDivisionError as exp:')
    print(f'\t예외발생 이유: {exp}')

except ValueError as exp:
    print('except ValueError as exp:')
    print(f'\t예외발생 이유: {exp}')

# %% 한번에 여러 예외 처리 구현
try:
    x = int(input('정수 입력 > '))
    y = int(input('정수 입력 > '))
    print('{} × {} = {}'.format(x, y, x * y))
    print('{} ÷ {} = {}'.format(x, y, x / y))

except (ZeroDivisionError, ValueError) as exp:
    print(f'\t예외발생 이유: {exp}')

# %% 10-03variustryexcept.py	두 정수의 곱과 나눔 연산에서의 예외 처리 구현 
while True:
    try:
        xstr = input('정수 입력 > ')
        x = int(xstr)
        y = int(input('0이 아닌 정수 입력 > '))
        prod = x * y
        divd = x / y
        
    except ZeroDivisionError as exp:
        print('except ZeroDivisionError as exp:')
        print(f'예외발생 유형: {type(exp)}')
        print(f'예외발생 이유: {exp}')
        print('0으로는 나눌 수 없습니다.')

    except ValueError as exp:
        print('except ValueError as exp:')
        print(f'예외발생 유형: {type(exp)}')
        print(f'예외발생 이유: {exp}')
        print('입력한 값이 정수가 아닙니다.')    

    else:
        print(f'{x} × {y} = {prod}')
        print(f'{x} ÷ {y} = {divd}')
        
    finally:
        if xstr in ['x', 'X']:
            print('종료 합니다.')
            break
        print('다시 해 보세요.\n')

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

# %% 사용 안함
import sys
assert ('linux' in sys.platform), "This code runs on Linux only."

data = 5
assert data >= 10, 'data < 10'

# %%
import sys
sys.platform
sys.version

# %%
assert sys.version[:4] == '3.12', "파이썬 버전 3.12에서만 가능합니다." 

# %%
import sys
assert sys.version[:4] == '3.12', "파이썬 버전 3.12에서만 가능합니다." 

# %%
import sys
sys.version

# %%
pl = {}
pl['java'] = 1995
print(f'{pl['java']}')

# %%
def check_age(age):
    assert age >= 18, "나이는 18세 이상이어야 합니다."  
    return "성인"

check_age(18)
check_age(17)

# %%
def check_age(age):
    assert age >= 18, "나이는 18세 이상이어야 합니다."  
    return "성인"

try:
    check_age(18)
    check_age(17)
except Exception as e:
    print(f'예외발생 유형: {type(e)}')
    print(f'예외발생 이유: {e}')

# %% 코딩 예제 10-05assertexcept.py
def check_age(age):
    """
    나이가 18세 이상인지 확인하고, 18세 미만인 경우 예외를 발생시킵니다.

    Args:
        age (int): 나이

    Returns:
        str: "성인" 또는 "미성년자"
    """
    assert age >= 18, "나이는 18세 이상이어야 합니다."
    
    return "성인"

def main():
    try:
        user_age = int(input("나이를 입력하세요: "))
        result = check_age(user_age)
        print(f"당신은 {result}입니다.")

    except ValueError:
        print("유효한 나이를 입력해주세요.")

    except AssertionError as e:
        print(e)

if __name__ == "__main__":
    main()

# %% 2절 

# %% 현재 디렉토리로 이동
import os
# os.chdir('D:\(2024 원드라이브 백업)\10. 개인집필\2025 [최신 파이썬 완전정복] 강의자료\py3 code\ch10')
os.getcwd()

# %% 파일 생성 1
# IDLE이나 쉘에서 실행하지 말고 인터프리터로 직접 실행 
file = open('python.txt', 'w')
file.write('python file output')
file.close()

# %%
print(type(file))

# %% 파일 읽기 1
file = open('python.txt', mode='r')
print(file.read())
file.close()

# %% 10-06writereadfile.py 파일에 ‘파이썬 철학’ 쓰기와 읽기 
f = open('pyzen.txt', 'wt')
f.write('파이썬 철학\n')
f.write('아름다움이 추한 것보다 낫다.\n')
f.write('명시적인 것이 암묵적인 것보다 낫다.\n')
f.close()

f = open('pyzen.txt', mode='r')
s = f.read() 
print(s)
f.close()

#%% 리스트를 반환하는 readlines()
f = open('pyzen.txt', mode='r')
lines = f.readlines() 
print(lines)
f.close()

# %%
help(open)

# %% 
f = open('pyzen.txt', 'r')
for line in f.readlines():
    print(line)
f.close()

# %%
f = open('pyzen.txt', 'r')
list(f)

# %% 
f = open('pyzen.txt', 'r')
for line in f:
    print(line)
f.close()

# %% readline()으로 파일의 모든 내용 출력 1
f = open('pyzen.txt', 'r')

line = f.readline()
while line: # while line != '':
    print(line)
    line = f.readline()
f.close()

# %% readline()으로 파일의 모든 내용 출력 2
f = open('pyzen.txt', 'r')

while True:
    line = f.readline()
    if not line: break
    print(line)

f.close()

# %% 10-07readlinefile.py	파일에서 한 줄씩 읽어 콘솔에 출력 처리 
# 방법 1
f = open('pyzen.txt', 'r')
while True:
    line = f.readline()
    if not line: break
    print(line, end = '')
    #print(line.strip('\n'))
f.close()

# 방법 2
f = open('pyzen.txt', 'r')
for line in f.readlines():
    print(line, end = '')
    # print(line.strip('\n'))
f.close()

# 방법 3
f = open('pyzen.txt', 'r')
for line in f:
    print(line, end = '')
    # print(line.strip('\n'))
f.close()

# %% try except 예외 처리
try:
    f = open('pyzen.txt', 'r')
except FileNotFoundError as e:
    print('예외처리:', e)
else:
    print(f.read())
    f.close()

# %% 10-08exceptreadfile.py	파일 읽기에 예외 처리 
try:
    f = open('pyzen.txt', mode='r')
    
except FileNotFoundError as e:
    print(e)
    print(' 파일 읽기 실패! '.center(30, '*'))

else:     
    for line in f.readlines():
        print(line.strip('\n'))
    f.close()
    print(' 파일 읽기 완료! '.center(30, '*'))

finally:
    print(' 프로그램 종료! '.center(30, '*'))
    
# %% with as
with open('data.txt', mode='w') as file:
    file.write('파이썬')

# %% with as
with open('data.txt', mode='r') as file:
    print(file.read())

# %% mode='w'
with open('mode.txt', mode='w') as file:
    file.write("mode='w'")

with open('mode.txt', mode='w') as file:
    file.write("모드 'w'")

with open('mode.txt', mode='r') as file:
    print(file.read())

# %% mode='x'
lst = ['파일 처리 모드\n', "mode='x'\n", "mode='rt'\n"]
with open('modex.txt', mode='x') as file:
    file.writelines(lst)

# %%
with open('modex.txt', mode='rt') as file:
    for line in file:
        print(line, end='')

# %% 10-09forinfile.py	파일 자체를 사용해 한 줄씩 읽어 콘솔에 출력 처리 
lst = ['파일 처리 모드\n', "mode='x'\n", "mode='rt'\n" ]

try:
    with open('modex.txt', mode='x') as file:
        file.writelines(lst)
    print(' 파일 쓰기 완료! '.center(30, '*'))
    
except FileExistsError as e:
    print(e)
    print(' 파일 쓰기 실패! '.center(30, '*'))
    
else:
    with open('modex.txt', mode='rt') as file:
        for line in file:
            print(line, end='')
    print(' 파일 읽기 완료! '.center(30, '*'))

# %%
# # 파일을 쓰기 모드로 열고 내용을 쓰는 예제
with open('example.txt', 'w') as file:
    file.write('이것은 파일에 쓰여진 내용입니다.\n')
    file.writelines(['첫 번째 줄\n', '두 번째 줄\n'])

with open('example.txt', 'rt') as file:
    for line in file:
        print(line, end='')

# %%
value = [10, 20, 30]
with open("value.bin", "wb") as f:
    f.write(bytes(value))

# %%
with open("value.bin", "rb") as f:
    data = f.read()
    print(data)
    print(list(data))

# %%
value = b'python binary data'
with open("data.bin", "wb") as f:
    f.write(value)

# %%
with open("data.bin", "rb") as f:
    data = f.read()
    print(data)
    print(data.decode('ascii'))

# %%
import pickle as pk 

with open('pydata.pic', mode='wb') as f:
    #파이썬 자료형 value를 파일 f에 쓰기
    value = 10
    pk.dump(value, f)

# %% 10-10dumpbinaryfile.py	다양한 파이썬 자료형을 바이너리 파일로 출력  
import pickle as pk 

month = {1: 'January', 2: 'February', 3: 'March', 4: 'April'}
month[5] = 'May'
month[6] = 'June'
lst = ['pascal', 'python', 'java']

# 바이너리 파일 쓰기
with open('dicmonth.pic', mode='wb') as f:
    pk.dump(month, f)
    pk.dump(lst, f)

print(' 바이너리 파일 쓰기 완료! '.center(30, '*'))

# %% 10-11loadbinaryfile.py 파이썬 자료형이 저장된 바이너리 파일에서 입력 
import pickle as pk 

# 바이너리 파일 읽기
try:
    with open('dicmonth.pic', mode='rb') as f:
        dmon = pk.load(f)
        pl = pk.load(f)

except FileNotFoundError as e:
    print(e)
    print(' 파일 읽기 실패! '.center(30, '*'))

else:     
    print(dmon)
    print(pl)
    print('  바이너리 파일 읽기 완료! '.center(30, '*'))

finally:
    print(' 프로그램 종료! '.center(30, '*'))

# %%
import os
os.rename('pyfile.txt', '파일수정삭제.txt') #파일 이름 수정
os.remove('파일수정삭제.txt') #파일 삭제

dir(os)

# %% 10-12renamefile.py 파일 이름 수정과 삭제 
import os

try:
    with open('pyfile.txt', mode='w') as file:
        file.write('파일 이름 수정과 삭제')
    
    os.rename('pyfile.txt', '파일수정삭제.txt') #파일 이름 수정
    os.remove('파일수정삭제.txt') #파일 삭제

except Exception as e:
    print('예외발생: ', e)

else:
    print('파일 수정 삭제 성공!')

# %% 폴더 생성과 삭제
import os
os.mkdir("python fold")
os.rmdir("python fold")

# %% 10-13listfolder.py 현재 폴더 하부 목록 출력 
import os

dname = os.getcwd() #현재 폴더명을 저장
print('현재 폴더:', dname)

fs = os.listdir(dname) #현재 폴더의 하부 목록을 저장
for f in fs:
    if os.path.isfile(f): #파일 구분
        print('\t파일:', f)
    elif os.path.isdir(f): #폴더 구분
        print('\t폴더:', f)

# %% 본문 종료
