# 5-8
import random as rd

# 1에서 20까지의 난수 5개를 두 번 얻어서 각각 집합인 변수 A,B에 저장한다. 집합 A와 B의 합,교,여,차 집합을 구해 출력

A = set(rd.sample(list(range(1,21)),5))
B = set(rd.sample(list(range(1,21)),5))

print(A)
print(B)

print(f'A | B = {A.union(B)}')
print(f'A & B = {A.intersection(B)}')
print(f'A - B = {A.difference(B)}')
print(f'A ^ B = {A.symmetric_difference(B)}')