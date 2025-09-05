# %% 코딩 예제 08-09strmapping.py
# 문자열을 역순과 대문자로 변환하는 map()
def my_reverse(s):
    return s[::-1]

langs = ['java', 'python', 'c/c++', 'kotlin']
print(list(map(my_reverse, langs)))

print(list(map(lambda s: s[::-1], langs)))
print(list(map(lambda s: s.upper(), langs)))

print(list(map(str.capitalize, langs)))
print(list(map(str.upper, langs)))
