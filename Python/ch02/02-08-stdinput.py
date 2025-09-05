# %% 코딩 예제 02-08-stdinput.py	표준 입력으로 면적 출력
# 표준 입력
width = float(input("실수로 가로 길이 입력 >> "))
height = int(input("정수로 세로 길이 입력 >> "))
print("가로:", width)
print("세로:", height)

# 계산 및 출력
area = height * width
print("삼각형의 넓이는", area/2, "입니다.")
print("사각형의 넓이는", area, "입니다.")
