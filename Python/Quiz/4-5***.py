# 4-5 
#문자열으로 리스트를 만들어 부분리스트 참조인 슬라이스를 위한 세개의 정수를 표준 입력받아 슬라이스 결과를 출력

hp = 'HelloPython!'
s = list(hp)
print('+ 012345678901')
print('  ' + hp)
print('- 210987654321')

while True:
    a,b,c = input("슬라이스[?:?:?] 3개 입력").split()
    a=int(a)
    b=int(b)
    c=int(c)
    if c == 0:
        print(" 종료 ".center(30,"*"))
        break
    print(f'{s[a:b:c]}')

