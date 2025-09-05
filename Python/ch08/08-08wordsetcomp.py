# %% 코딩 예제 08-08wordsetcomp.py
# 영어 문장에서 단어를 집합으로 만드는 컴프리헨션
sentence = "Lists are a workhorse data type in Python, and many programs manipulate a list at some point."

# 모두 소문자로 변환해서 .과 ,을 제거한 후 단어 리스트를 생성 
words = sentence.lower().replace('.', '').replace(',', '').split()
print(words)

# 문장의 단어를 구성하는 집합 컴프리헨션
unique_words = {word for word in words}
print(unique_words)
