# %% 코딩 예제 08-15evennumber.py
def all_even():
    n = 0
    while True:
        yield n
        n += 2

# 제너레이터 선언
evens = all_even() 
# 천번 호출
for _ in range(1000):
    next(evens)

# 다음 짝수 출력    
print(next(evens))
