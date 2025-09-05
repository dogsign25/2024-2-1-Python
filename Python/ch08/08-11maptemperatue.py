# %% 코딩 예제 08-11maptemperatue.py
# 섭씨와 화씨의 변환
def to_fahrenheit(c):
    return 9 / 5 * c + 32

def to_celsius(f):
    return (f - 32) * 5 / 9

celsius_temps = [-10, 0, 20, 30, 40]
fahr_temps = [0, 20, 40, 60, 80]

print(list(map(to_fahrenheit, celsius_temps)))
print(list(map(to_celsius, fahr_temps)))

deg1 = list(map(lambda c: 9 / 5 * c + 32, celsius_temps))
deg2 = list(map(lambda f: (f - 32) * 5 / 9, fahr_temps))
print(list(map(lambda x: f'{x:.2f}', deg1)))
print(list(map(lambda x: f'{x:.2f}', deg2)))

## 온도 변환 이후 f'str'로 소수점 이하 3자리만 출력 
print(list(map(lambda c: f'{9 / 5 * c + 32:.3f}', celsius_temps)))
print(list(map(lambda x: f'{(x - 32) * 5 / 9:.3f}', fahr_temps)))
