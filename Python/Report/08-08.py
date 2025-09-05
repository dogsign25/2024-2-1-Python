# 영어단어를 집합으로 만드는 컴프리헨션

sentence = "List are a workhorse data type in Python, " \
"and many programs manipulate a list at some point."

words = sentence.lower().replace('.','').replace(',','').split()
print(words)

unique_words = {word for word in words}
print(unique_words)