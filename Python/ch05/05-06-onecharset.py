# %% 코딩 예제 05-06onecharset.py
# 1. 집합 기호 {}로 원소 나열
nuts = {'밤', '잣'}
# 2. 내장 함수 set('문자열')
planets = set('해달별')
# 3. 내장 함수 set([])
fruits = set(['감', '귤'])

# 4. 집합 원소로 튜플과 문자열
things = {('밤', '잣'), ('감', '귤'), '해달'}
#things = {['밤', '잣'], ('감', '귤'), '해달'} #오류 발생

# 5. 집합 출력
print(nuts)
for i in nuts:
    print(i, end=' ')
print()

print(planets)
print(fruits)
print(things)

