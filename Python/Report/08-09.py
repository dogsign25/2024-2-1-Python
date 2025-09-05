# 문자열을 역순과 대문자로 변환하는 map()

def my_reverse(s):
    return s[::-1]

lang = ['java','python','c/c++','kotlin']
print(list(map(my_reverse,lang)))

print(list(map(lambda s:s[::-1],lang)))
print(list(map(lambda s:s.upper(),lang)))

print(list(map(str.capitalize,lang)))
print(list(map(str.upper,lang)))