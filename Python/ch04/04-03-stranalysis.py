# 텍스트 입력 받기
text = input("텍스트를 입력하세요: ")
# 입력받은 텍스트 출력
print("입력한 텍스트:")
print(text)

# 단어 리스트 입력 받기
words_input = input("단어 리스트를 입력하세요 (단어들을 공백으로 구분): ")
words_list = words_input.split()

# 단어 리스트 출력
print("단어 리스트:")
print(words_list)

# 입력한 단어 리스트의 개수 세기
for word in words_list:
    count = text.count(word)
    print(f"'{word}' 단어 개수: {count}개")

# 특정 단어 위치 찾기
search_word = input("찾고 싶은 단어를 입력하세요: ")
position = text.find(search_word)

if position != -1:
    print(f"'{search_word}' 단어의 위치: {position}번째 문자부터 시작")
else:
    print(f"'{search_word}' 단어를 찾을 수 없습니다.")

# 단어를 공백으로 연결하여 문장으로 만들기
new_sentence = ' '.join(words_list)

# 새로운 문장 출력
print("새로운 문장:")
print(new_sentence)
