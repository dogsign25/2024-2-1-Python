# ==========================
# ====== 학습내용 점검 ======
# ==========================

# %% checks learning contents

# %% 1
[1, 2, 3]
(1, 2, 3)
'p'
{1, 2, 3}
{1:1, 2:4, 3:9}
bytes(b'py')
bytearray(b'python')
(1)

type([1, 2, 3])
type((1, 2, 3))
type('p')
type({1, 2, 3})
type({1:1, 2:4, 3:9})
type(bytes(b'py'))
type(bytearray(b'python'))
type((1))

# %% 2
s1 = 'Beautiful is better than ugly.'
s2 = 'Explicit is better than implicit.'

s1.split()[-1]
s2.replace('is', 'was')
s1.count('i')
s2.find('pli')

s1.index('auti')
s2.split()[0].lower()
s1.split()[1].upper()
s2.title()

# 2-1
s1.split()[-1]
# 2-2
s2.replace('is', 'was')
# 2-3
s1.count('i')
# 2-4
s2.find('pli')

# 2-5
s1.index('auti')
# 2-6
s2.split()[0].lower()
# 2-7
s1.split()[1].upper()
# 2-8
s2.title()

# %% 3
foods = ['우유', '과자', '김밥']
rng = range(10)

print(list(foods)[0])
print(list(rng)[2])
print(list(rng)[-9])
print(list(rng)[-2])
print(tuple(rng)[-1])
print(tuple(foods)[2])
print(tuple(rng)[-10])
print(tuple(rng)[-8])

# %% 4 
wlist = ['밥','삶','길','죽','꿈','차','떡','복','말']

print(wlist[::-1])
print(wlist[1::2])
print(wlist[-1:-9:-2])
print(wlist[-2:0:-3])
print(wlist[2:10:3])
print(wlist[-2:-10:-2])
print(wlist[1:-1])
print(wlist[-2:0:-1])

# %% 5 
pl = ['java', 'python']
os = ['window', 'ios']
lst = list(range(1, 6))
day = list('월화수')

print(pl + os)
print(os * 2)
print(lst + day)
print(2 * lst)

pl += ['kotlin']; print(pl[2])
os += 'unix'; print(os)
lst += [7]; print(lst)
day += ['목']; print(day)

# %% 6 
day = list('월화수')

day.insert(0, '일'); print(day)
day.append('목'); print(day)
day.append('목'); print(day)
day.pop(); print(day)
day.remove('일'); print(day)
day.clear(); print(day)

# %% 7
# 7-4
[1, 2, 3][1]= 5
list(range(3))[1]= 5
(1, 2, 3)[1]= 5
bytearray(b'python')[0] = ord('P')

# =============================
# ====== 도전! 프로그래밍 ======
# =============================

# %% Challenge Programming

# %% Q1
time = input('시각 정보(16:30:15) 입력 >> ')
hours, mins, secs = time.split(':')
print('입력 시각 정보: %s' % time)
print('{}시 {}분 {}초'.format(hours, mins, secs))

# %% Q2 check leap year
import random

lst1 = list(random.choices(range(1, 31), k=10))
print('중복을 허락')
print('리스트', lst1)    
print('정렬 리스트', sorted(lst1))    
print('역순 리스트', sorted(lst1, reverse=True))    

print()
print('중복을 불허')
lst2 = list(random.sample(range(1, 31), k=10))
print('리스트', lst2)    
print('정렬 리스트', sorted(lst2))    
print('역순 리스트', sorted(lst2, reverse=True))    

# %% Q3
korean = ('정렬', '튜플', '목록', '사전')
english = ('sorting', 'tuple', 'list', 'dictionary')

instr = input('찾을 단어 입력 ? ')
if instr in korean:
    print(f'{instr}: {english[korean.index(instr)]}')
else:
    print(f'{instr}: 사전에 없습니다.')

# %% Q4
url = 'https://docs.python.org/3/tutorial'
index = url.find(':')
print(url[:index])
index = url.find('//') + 2
print(url[index: index + len('docs.python.org')])
index = url.rfind('/') + 1
print(url[index:])

# %% Q5
hp = 'HelloPython!'
s = list(hp)
print('+ 012345678901')
print('  ' + hp)
print('- 210987654321')

while True:
    start, stop, step = input('슬라이스[?:?:?] 3개 입력 >> ').split() 
    start = int(start)
    stop = int(stop)
    step = int(step)
    if step == 0:
        break
    print(s[start:stop:step])
print(" 종료 ".center(32, '*'))

# %% Q6
str = input('문자열 입력 >> ')
strLen = len(str)
print('참조할 첨자: 0 ~ {}'.format(strLen-1))
n = int(input('참조할 첨자 입력 >> '))
print('문자열:', str, ', 길이:', strLen)
print('참조 문자:', str[n])

# %% Q7
sports = ['축구', '야구', '농구', '배구']

sports.insert(1, 11)
sports.insert(3, 9)
sports.insert(5, 5)
sports.insert(7, 6)
print('메소드 insert()로 팀원 수 삽입')
print(sports)
print()

sports = ['축구', '야구', '농구', '배구']
for i in range(1, len(sports)*2, 2):
    sports.insert(i, '')
print("메소드 insert()로 '' 삽입")
print(sports)
print()
    
num = [11, 9, 5, 6]
sports[1::2] = num
print("슬라이스 sports[1::2]에 num을 대입")
print(sports);
print()

# %% Q8
from random import randint 

#리스트 생성
lst = []
for _ in range(10):
    lst.append(randint(1, 99))
print('리스트: ', lst)
#함수 list(), sorted

tup = tuple(lst)
print('튜플: ', tup)
print('튜플 정렬된 리스트: ', sorted(tup))
print()

#함수 sum, len, max, min
print(f'합: {sum(tup)}, 항목수: {len(tup)}')
print(f'최대: {max(tup)}, 최소: {min(tup)}, 평균: {sum(tup)/len(tup):.2f}')

# %% end
