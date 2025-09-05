# 1. 목록을 튜플로 저장
color = ('green', 'blue', 'indigo', 'violet')

# 2. 튜플에서 원소 접근
print("색상 목록:")
for friend in color:
    print(friend, end = ' ')

# 3. 튜플에서 원소 추가 (새로운 친구 추가)
new_color = "orange"
color += (new_color,)

# 4. 친구 목록 다시 출력
print("\n색상 목록 (새로운 색상 포함):")
for c in color:
    print(c, end = ' ')

# 5. 튜플의 길이 확인
num = len(color)
print(f"\n색상 수: {num}개")

# 6. 튜플을 정렬하여 알파벳순으로 출력
sorted_color = sorted(color)
print("\n알파벳순으로 정렬된 색상 목록:")
for c in sorted_color:
    print(c, end = ' ')
