# 다양한 딕셔너리 컴프리헨션 생성

s = 'python'
chr_dict = {c:ord(c) for c in s}
print(chr_dict)

from random import randint
rand_dict = {i:randint(0,i) for i in range(5)}
print(rand_dict)

words = ['apple','banana','pear']
len_dict = {word: len(word) for word in words}
print(len_dict)

sentence = "I love Python because Python is versatile"
word_freq = {word:sentence.count(word) for word in sentence.split()}
print(word_freq)