# 문자에서 모음만 추출해내는 필터함수

letters = list('python java')

def filter_vowels(letter):
    vowels = ['a','e','i','o','u']
    return letter in vowels

filtered_vowels = filter(filter_vowels,letters)

vowels = list(filtered_vowels)
print(vowels)