# -*- coding: utf-8 -*-
"""
Created on Wed Feb 27 10:32:33 2019

11장 본문의 모든 코드
@author: Kang Hwan Soo
"""
#%% 11장 1절

#%% 구문 오류 
for i range(3):
 
#%% 예외 발생 
10 / 0

#%% 예외 발생 
data += 1

#%% 예외 발생 
n = int('3,000')

#%% 예외 발생 
import module

#%% 예외 발생 
a = []
a[0]

#%% 예외 발생 
f = open('data.txt', 'r')

#%% 예외 처리 
try:
    10 / 0
except:
    pass
    
#%% 예외 처리
try:
    10 / 0
except:
    print('예외가 발생했습니다.')

#%% 예외 처리
try:
    10 / 0
except Exception as e:
    print('예외발생 이름: {}'.format(type(e)))
    print('예외발생 이유: {}'.format(e))

#%% 11-01basictryexcept.py	잘못된 문자열을 정수로 변환 시 예외 처리 
try:
    data = int('3.67')
except Exception as e:
    print('예외발생 이름: {}'.format(type(e)))
    print('예외발생 이유: {}'.format(e))
    
#%% 예외 IndexError 처리
try:
    print([1, 2, 3][4])
except IndexError as e:
    print('예외발생 이름: {}'.format(type(e)))
    print('예외발생 이유: {}'.format(e))

#%% 예외 KeyError 처리
try:
    print({'name':'python', 'year':1991, 'developer':'귀도'}['owner'])
except KeyError as e:
    print('예외발생 이름: {}'.format(type(e)))
    print('예외발생 이유: {}'.format(e))

#%% 예외 LookupError 처리
try:
    print({'name':'python', 'year':1991, 'developer':'귀도'}['owner'])
except LookupError as e:
    print('예외발생 이름: {}'.format(type(e)))
    print('예외발생 이유: {}'.format(e))

#%%
try:
    print('python'[0])
    #print('python'[6])
except IndexError as e:
    print('예외발생 이름: {}'.format(type(e)))
    print('예외발생 이유: {}'.format(e))
else:
    print('예외 없이 잘 실행되었습니다.')
finally:
    print('예외처리가 잘 되는군요!')

#%% 11-02tryexceptelsefinally.py	IndexError 예외 처리
lst = ['C/C++', 'java', 'c#', 'python']

try:
    print(lst[4])
#    print(lst[0])
except Exception as e:
    print('예외발생 이름: {}'.format(type(e)))
    print('예외발생 이유: {}'.format(e))
else:
    print('예외 없이 잘 실행되었습니다.')
finally:
    print('예외처리가 잘 되는군요!')
     
#%% 11-03kilometertomile.py  마일로 변환 시 예외 처리
from tkinter import *

def tomile(kilometer):
    return round(kilometer * 0.6213, 2)

def clicked():
    def insertmile(sdata):
        mile.delete(0, END) #이전의 자료를 비우고
        mile.insert(0, sdata) #새로 변환된 자료를 쓰고
    try:
        fmeter = float(kmeter.get()) #엔트리 kmeter에서 값 가져오기
    except ValueError as e:
        print('킬로미터 입력에 문제가 있습니다.')
        print('예외발생 이름: {}'.format(type(e)))
        print('예외발생 이유: {}'.format(e))
        insertmile('다시 입력하세요!')
    else:
        print('킬로미터 입력이 잘 되었습니다.')
        print('킬로미터 입력 값:', fmeter) #디버깅을 위해 출력
        insertmile(str(tomile(fmeter)))
    finally:
        print('킬로미터 입력 예외 처리가 잘 되는군요!')

win = Tk()
win.title('거리 킬로미터(km)를 마일(mile)로 변환')
 
lbcel = Label(win, text="킬로미터(km)", width=20)
lbfar = Label(win, text="마일(mile)")
lbcel.grid(row=0, column=0)
lbfar.grid(row=1, column=0)

kmeter = Entry(win, width=20)
mile = Entry(win)
kmeter.grid(row=0, column=1)
mile.grid(row=1, column=1)

cvt = Button(win, text="마일(mile)로 변환", width=20, command = clicked)
cvt.grid(row=2, column=0, columnspan=2)
 
win.mainloop()

#%% 여러 예외 처리 구현
try:
    y = int(input('정수 입력 > '))
    y = int(input('정수 입력 > '))
    print('{} × {} = {}'.format(x, y, x * y))
    print('{} ÷ {} = {}'.format(x, y, x / y))
except ZeroDivisionError as exp:
    print('except ZeroDivisionError as exp:')
    print('\t예외발생 이유: {}'.format(exp))
except ValueError as exp:
    print('except ValueError as exp:')
    print('\t예외발생 이유: {}'.format(exp))

#%% 한번에 여러 예외 처리 구현
try:
    y = int(input('정수 입력 > '))
    y = int(input('정수 입력 > '))
    print('{} × {} = {}'.format(x, y, x * y))
    print('{} ÷ {} = {}'.format(x, y, x / y))
except (ZeroDivisionError, ValueError) as exp:
    print('\t예외발생 이유: {}'.format(exp))

#%% 11-04variustryexcept.py	두 정수의 곱과 나눔 연산에서의 예외 처리 구현 
while True:
    try:
        xstr = input('정수 입력 > ')
        x = int(xstr)
        y = int(input('0이 아닌 정수 입력 > '))
        prod = x * y
        divd = x / y
        
    except ZeroDivisionError as exp:
        print('except ZeroDivisionError as exp:')
        print('\t예외발생 이름: {}'.format(type(exp)))
        print('\t예외발생 이유: {}'.format(exp))
        print('\t0으로는 나눌 수 없습니다.')
    except ValueError as exp:
        print('except ValueError as exp:')
        print('\t예외발생 이름: {}'.format(type(exp)))
        print('\t예외발생 이유: {}'.format(exp))
        print('\t입력한 값이 정수가 아닙니다.')    
    else:
        print('{} × {} = {}'.format(x, y, prod))
        print('{} ÷ {} = {}'.format(x, y, divd))
        
    finally:
        if xstr in ['x', 'X']:
            print('종료 합니다.')
            break
        print('다시 해 보세요.\n')

#%% 11-05raiseexcetion.py	직접 예외를 발생시켜 예외 처리
import math

try:
    n = int(input('양의 정수 입력 > '))
    if n <= 0: 
        raise Exception('양의 정수를 입력하세요.')
        
except ValueError as exp:
    print('\t예외발생 이름: {}'.format(type(exp)))
    print('\t예외발생 이유: {}'.format(exp))
    print('\t입력한 값이 정수가 아닙니다.')    
except Exception as e:
    print('\t예외발생 이름: {}'.format(type(e)))
    print('\t예외발생 이유: {}'.format(e))
    print('\t입력한 값이 양의 정수가 아닙니다.')    
    
else:
    print('{}! = {}'.format(n, math.factorial(n)))
    
finally:
    print(' 프로그램 종료! '.center(30, '*'))


#%% 중간점검 1, 11-chk01.py 
try:
    5 / 0
except Exception as e:
    print(type(e))

#%% 중간점검 1, 11-chk01.py 
try:
    data = 3 + 4
except Exception as e:
    print(type(e))
else:
    print(data)

#%% 중간점검 2, 11-chk02.py 
try:
    10 / 0
except Exception as e:
    print(type(e))

try:
    float('3.4f')
except Exception as e:
    print(type(e))

#%% 11장 2절 

#%% 파일 생성 1
file = open('python.txt', 'w')
file.write('python file output')
file.close()

#%% 파일 읽기 1
file = open('python.txt', mode='r')
print(file.read())
file.close()

#%% 11-06writereadfile.py 파일에 ‘파이썬 철학’ 쓰기와 읽기 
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

#%% readline()으로 파일의 모든 내용 출력 1
f = open('pyzen.txt', 'r')

line = f.readline()
while line:
    print(line)
    line = f.readline()
f.close()

#%% readline()으로 파일의 모든 내용 출력 2
f = open('pyzen.txt', 'r')

while True:
    line = f.readline()
    if not line: break
    print(line)

f.close()

#%% 11-07readlinefile.py	파일에서 한 줄씩 읽어 콘솔에 출력 처리 
f = open('pyzen.txt', 'r')

while True:
    line = f.readline()
    if not line: break
    print(line, end = '')
    #print(line.strip('\n'))
f.close()

#%% try except 예외 처리
try:
    f = open('pyzen.txt', 'r')
except FileNotFoundError as e:
    print('예외처리:', e)
else:
    print(f.read())
    f.close()

#%% 11-08exceptreadfile.py	파일 읽기에 예외 처리 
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
    
#%% with as
with open('data.txt', mode='w') as file:
    file.write('파이썬')

#%% with as
with open('data.txt', mode='r') as file:
    print(file.read())

#%% mode='w'
with open('mode.txt', mode='w') as file:
    file.write("mode='w'")

with open('mode.txt', mode='w') as file:
    file.write("모드 'w'")

with open('mode.txt', mode='r') as file:
    print(file.read())

#%% mode='x'
with open('mode.txt', mode='x') as file:
    file.write("mode='x'")

#%% 11-09forinfile.py	파일 자체를 사용해 한 줄씩 읽어 콘솔에 출력 처리 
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
    
#%%
import pickle as pk 

with open('pydata.pic', mode='wb') as f:
    #파이썬 자료형 value를 파일 f에 쓰기
    value = 10
    pk.dump(value, f)

#%% 11-10dumpbinaryfile.py	다양한 파이썬 자료형을 바이너리 파일로 출력  
import pickle as pk 

month = {1: 'January', 2: 'February', 3: 'March', 4: 'April'}
month[5] = 'May'
month[6] = 'June'
lst = ['pascal', 'python', 'java']

#바이너리 파일 쓰기
with open('dicmonth.pic', mode='wb') as f:
    pk.dump(month, f)
    pk.dump(lst, f)

print(' 바이너리 파일 쓰기 완료! '.center(30, '*'))

#%% 11-11loadbinaryfile.py	파이썬 자료형이 저장된 바이너리 파일에서 입력 
import pickle as pk 

#바이너리 파일 읽기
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

#%% 11-12renamefile.py 파일 이름 수정과 삭제 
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

#%% 폴더 생성과 삭제
import os
os.mkdir("python fold")
os.rmdir("python fold")

#%% 11-13listfolder.py 현재 폴더 하부 목록 출력 
import os

dname = os.getcwd() #현재 폴더명을 저장
print('현재 폴더:', dname)

fs = os.listdir(dname) #현재 폴더의 하부 목록을 저장
for f in fs:
    if os.path.isfile(f): #파일 구분
        print('\t파일:', f)
    elif os.path.isdir(f): #폴더 구분
        print('\t폴더:', f)

#%% 중간점검 3, 11-chk03.py 
lst = ['text file\n', 'binary file\n']

with open('check.txt', 'w') as f:
    f.writelines(lst)

#%% 중간점검 4, 11-chk04.py 
with open('check.txt') as f:
    print(f.read())

#%% 프로젝트 Lab 11-pl01-raiseexception.py 표준 입력 값의 다양한 예외 처리
while True:
    try:
        base = int(input('입력할 정수의 진수(base)는? [2, 8, 10, 16 중의 하나] '))
        if not base in (2, 8, 10, 16):
            raise ValueError('2, 8, 10, 16 중의 하나를 입력하세요')
    except Exception as e:
        print('예외발생 원인: %s\n' % e)
    else:
        print()
        break

check = {2:'01', 8:'01234567', 10:'0123456789', 16:'0123456789abcdefABCDEF'}
while True:
    try:
        invar = input(str(base) + '진수 정수 입력 >> ')
        for digit in invar:
            if digit not in check[base]:
                raise ValueError('%d진수를 입력하세요' % base)
    except Exception as e:
        print('예외발생 원인: %s\n' % e)
    else:
        print()
        break

data = int(invar, base) #입력 문자열을 base 진수로 변환
#여러 진수로 출력
print('2진수:', bin(data))
print('8진수:', oct(data))
print('10진수:', data)
print('16진수:', hex(data))

#%% 프로젝트 Lab (share) 11-pl01-raiseexception.py 표준 입력 값의 다양한 예외 처리
while True:
    try:
        base = int(input('입력할 정수의 진수(base)는? [2, 8, 10, 16 중의 하나] '))
        if not base in (2, 8, 10, 16):
            raise ValueError('2, 8, 10, 16 중의 하나를 입력하세요')
    except Exception as e:
        print('예외발생 원인: %s\n' % e)
    else:
        print()
        break

check = {2:'01', 8:'01234567', 10:'0123456789', 16:'0123456789abcdefABCDEF'}
while True:
    try:
        invar = input(str(base) + '진수 정수 입력 >> ')
        data = int(invar, base) #입력 문자열을 base 진수로 변환
    except Exception as e:
        print('예외발생 원인: %s\n' % e)
    else:
        print()
        break

#여러 진수로 출력
print('2진수:', bin(data))
print('8진수:', oct(data))
print('10진수:', data)
print('16진수:', hex(data))

#%% 프로젝트 Lab 11-pl02-createtextfile.py 텍스트 파일을 생성하여 콘솔에 출력
while True:
    try:
        fname = input('파일명 입력 >> ')
        if fname == '':
            raise Exception('파일 이름을 입력하세요.')
    except Exception as e:
        print('예외 발생 이유: %s' % e)
    else:
        print('입력한 파일 이름: ', fname)
        break
    finally:
        print('예외 처리 수행')
    
with open(fname, 'w') as f:
    print('\n파일 %s에 여러 줄을 저장할 예정입니다.' % fname)
    print('한 줄씩 입력한 후 엔터를 누르시고')
    print('더 이상 없으시면 줄의 첫 열에서 그대로 엔터를 치세요!')
    
    while True:
        line = input()
        if not line: break
        f.write(line + '\n')
print(' 파일 쓰기 완료! '.center(30, '*'))

with open(fname, mode='rt') as f:
    for line in f:
        print(line, end='')
print(' 파일 읽기 완료! '.center(30, '*'))

#%% 프로젝트 Lab (share) 11-pl02-createtextfile.py 텍스트 파일을 생성하여 콘솔에 출력
while True:
    try:
        fname = input('파일명 입력 >> ')
        if fname == '':
            raise Exception('파일 이름을 입력하세요.')
    except Exception as e:
        print('예외 발생 이유: %s' % e)
    else:
        print('입력한 파일 이름: ', fname)
        break
    finally:
        print('예외 처리 수행')
    
with open(fname, 'w') as f:
    print('\n파일 %s에 여러 줄을 저장할 예정입니다.' % fname)
    print('한 줄씩 입력한 후 엔터를 누르시고')
    print('더 이상 없으시면 줄의 첫 열에서 그대로 엔터를 치세요!')
    
    while True:
        line = input()
        if not line: break
        f.write(line + '\n')
print(' 파일 쓰기 완료! '.center(30, '*'))

with open(fname, mode='rt') as f:
    print(f.read())
print(' 파일 읽기 완료! '.center(30, '*'))

#%% EOF 종료 
