# %% 코딩 예제 05-03seasondict.py
# 1. 사 계절의 한영 사전 형식 생성
season = {'봄': 'spring', '여름': 'summer', '가을': 'autumn', '겨울': 'winter'}

# 2. 사전에서 메소드 호출
print(season.keys())
print(season.items())
print(season.values())
print()

# 3. 메소드 keys()로 항목 순회
for key in season.keys():
    print(f'{key}: {season[key]}')
print()

# 4. 메소드 values()로 항목 순회
for value in season.values():
    print(f'{value}', end= ' ')
print()

# 5. 메소드 items()로 항목 순회
for item in season.items():
    print(f'{item[0]}, {item[1]}', end= ' ')
print()

# 6. 메소드 items()로 항목 순회
# 메소드 items()의 반환 값인 튜플을 한 변수에 저장한 경우, 항목 순회 2
for item in season.items():
    print('{} {}  '.format(*item), end= ' ')
print()
