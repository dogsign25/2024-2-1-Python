# %% 코딩 예제 09-02firstlettercount.py
from collections import defaultdict

words = ['강나루', '강가', '나비', '나침반', '파이썬', '파김치']

by_letter = defaultdict(list)
for word in words: # defaultdict는 바로 다음 코드가 가능
    by_letter[word[0]].append(word)
    
print(by_letter)        # 전체 출력
print(by_letter['강'])  # 각각의 키로 출력
print(by_letter['나'])  # 각각의 키로 출력
print(by_letter['파'])  # 각각의 키로 출력
