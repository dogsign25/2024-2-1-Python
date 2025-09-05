'''
다음 내용을 참고해 행렬의 곱을 출력하는 프로그램을 작성하시오
- 두 행렬은 numpy의 ndarray 객체를 사용
- 두 행렬은 a,b의 곱: 모듈 operator의 함수 matmul(a,b)
- 두 행렬은 a,b의 곱: 패키지 numpy의 함수 matmul(a,b)
- 두 행렬은 a,b의 곱: 연산자 @ 사용, a @ b
'''
import numpy as np
import operator as op

a = np.arange(1,3).reshape(2,1)
b = np.arange(1,3).reshape(1,2)

print('행렬 a: ')
print(a)
print('행렬 b: ')
print(b)
print()

print('op.matmul(a, b): ')
print(op.matmul(a, b))

print('np.matmul(a, b):')
print(np.matmul(a, b))

print('a @ b : ')
print(a @ b)