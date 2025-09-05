# %% 코딩 예제 07-06strcounter.py 문자열을 이용한 Counter 객체 생성
from collections import Counter

s = "numpy scipy python programming"
counter = Counter(s)

# 요소 'a'의 개수 확인
count_p = counter['p']
print(f"요소 'a'의 개수: {count_p}")

# 최다 출현 상위 5개 출력
for i, item in enumerate(counter.most_common(5)):
    print(f"{i+1}등 {item[0]}: {item[1]} ")
