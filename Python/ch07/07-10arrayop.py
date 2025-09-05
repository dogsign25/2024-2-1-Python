#%% 코딩 예제 07-10arrayop.py	1차원 배열의 사칙 연산
import numpy as np

aryA = np.array([3, 6, 9, 12, 15])
aryB = np.array([2, 3, 4, 5, 6])

print(aryA + aryB)
print(aryA - aryB)
print(aryA * aryB)
print(aryA / aryB)

lstA = list(aryA)
lstB = list(aryB)
print(lstA + lstB)
print(lstA * 2)
