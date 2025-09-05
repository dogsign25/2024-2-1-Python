# %% 코딩 예제 08-10rmcomma.py
# 콤마가 삽입된 문자열 원화를 정수로 변환
def to_int(num):
    return int(num.replace(",", ""))

wons = ["1,000", "200,000", "3,000,000"]
print(list(map(to_int, wons)))
print(list(map(lambda x: int(x.replace(",", "")), wons)))
