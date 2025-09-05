# %% 코딩 예제 08-03condcomp.py
# 영어 문자의 대소문자 구분하는 컴프리헨션 
s = 'Python'
lst = ['대' if str.isupper(c) else '소' for c in s]
print(list(s))
print(lst)

## 0은 'zero'로 추가
lst = ['zero' if i == 0 else 'odd' if i%2 == 1 else 'even' for i in range(5)]
print([i for i in range(5)])
print(lst)
