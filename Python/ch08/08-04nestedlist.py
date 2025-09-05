# %% 코딩 예제 08-04nestedlist.py 
# 중첩된 반복을 사용해 생성한 중첩된 2차원 리스트
a = [[i, j] for i in range(3) for j in range(2)]
b = [[i, j+1] for i in range(3) for j in range(2)]

print(a)
print(b)
