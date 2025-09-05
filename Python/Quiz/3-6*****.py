import random

winnumber = sorted(random.sample(range(1,46),6))
print("======== 모의로또 당첨 번호 ========")
print(winnumber)
print()

print("---------- 내 번호 확인 ----------")
mynumber = sorted(random.sample(range(1,46),6))
cnt = 0
for i in mynumber:
    if i in winnumber:
        print(i ,' O ', end=' ')
        cnt += 1
    else : 
        print(i,' X ', end=' ')

print()
print(f'{cnt}개 맞음')