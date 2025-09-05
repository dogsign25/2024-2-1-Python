# 다음 조건을 참고하여 컴퓨터가 정한 1에서 10사이 하나의 정수인 정답을 사용하여 사용자가 맞추는 프로그램을 작성하시오
import random


k = random.randint(1,10)
num = int(input("1에서 10까지의 수를 맞추세요 >>"))
while True:
    if(k>num):
        num = int(input(f"{num}보다 큰 수로 다시 입력 >>"))
    elif(k<num):
        num = int(input(f"{num}보다 작은 수로 다시 입력 >>"))
    else:
        print(f"축하합니다 {num}:정답입니다.")
        break

print(" 종료 " .center(24,"*"))
