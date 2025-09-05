# %% 코딩 예제 02-10-circle.py	모듈 math로 원의 정보 입력과 출력
# 원주율 pi를 사용하기 위해 모듈 math 불러오기
import math

# 모듈 math의 원주율 pi와 자연수(오일러수) e 출력
print('math.pi:{:.4f} math.e:{:.4f}'.format(math.pi, math.e))

# 표준 입력을 실수로 변환해 저장
radius = float(input("원의 반지름을 입력하세요: "))

# 연산과 출력
area = math.pi * radius ** 2
print(f"원의 둘레는 {2*math.pi*radius : 10.2f} 입니다.")
print(f"원의 넓이는 {area: 10.2f} 입니다." )
