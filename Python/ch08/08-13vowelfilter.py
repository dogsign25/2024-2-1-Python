# %% 코딩 예제 08-13vowelfilter.py
# 검사할 단어나 문장
letters = list('python java')

# 문자가 모음이면 True를 반환
def filter_vowels(letter):
    vowels = ['a', 'e', 'i', 'o', 'u']
    # return True if letter in vowels else False
    return letter in vowels

# 핕터 객체 생성
filtered_vowels = filter(filter_vowels, letters)
# 핕터 객체에서 리스트로 생성
vowels = list(filtered_vowels)
print(vowels) # 리스트 출력
