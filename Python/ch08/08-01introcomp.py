# %% 코딩 예제 08-01introcomp.py
# 간단한 리스트 컴프리헨션
lst1 = [i for i in range(10)]
lst2 = [[i, i+1] for i in range(5)]
lst3 = [{i+1: str(i+1) + '월'} for i in range(5)]

print(lst1)
print(lst2)
print(lst3)
