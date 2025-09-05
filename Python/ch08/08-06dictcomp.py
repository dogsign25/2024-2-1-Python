# %% 예제 코딩 08-06dictcomp.py
# 문자: 코드값으로 구성되는 사전
s = 'python'
chr_dict = {c: ord(c) for c in s}
print(chr_dict)

# 0 ~ 4 정수가 키, 난수로 값을 결정 
from random import randint 
rand_dict = {i: randint(0, i) for i in range(5)}
print(rand_dict)

# words 리스트의 각 단어를 키로 하고 해당 단어의 길이를 값으로 하는 딕셔너리
words = ['apple', 'banana', 'pear']
len_dict = {word: len(word) for word in words}
print(len_dict)

# 주어진 문장에서 각 단어를 키로 하고, 해당 단어의 빈도수를 값으로 하는 딕셔너리를 생성
sentence = "I love Python because Python is versatile"
word_freq = {word: sentence.count(word) for word in sentence.split()}
print(word_freq)
