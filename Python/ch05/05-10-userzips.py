# 1. Two lists 생성
names = ['철수', '영희', '민수']
ages = [25, 22, 30]

# 2. zip() 함수를 사용하여 리스트를 사전으로 묶기
user_info = dict(zip(names, ages))

# 3. 사용자 정보 출력
for name, age in user_info.items():
    print(f'{name}: {age}세')

# 4. 새로운 사용자 정보 추가
user_info['지영'] = 28
# 5. 사용자 정보 수정
user_info['철수'] = 26

# 6. 사용자 정보 삭제
if '민수' in user_info:
    del user_info['민수']

# 7. 모든 사용자의 나이 합계 계산
total_age = sum(user_info.values())

# 8. 사용자 정보 출력
print("\n사용자 정보:")
for name, age in user_info.items():
    print(f'{name}: {age}세')
# 9. 사용자 나이 정보 출력
print(f'\n나이 합계: {total_age}세')

'''
# 8. 가장 나이가 많은 사용자 찾기
oldest_user = max(user_info, key=user_info.get)
# 9. 가장 나이가 적은 사용자 찾기
youngest_user = min(user_info, key=user_info.get)
print(f'가장 나이가 많은 사용자: {oldest_user}')
print(f'가장 나이가 적은 사용자: {youngest_user}')

# 7. 나이가 25세 이하인 사용자 필터링
young_users = {name: age for name, age in user_info.items() if age <= 25}

# 12. 결과 출력
print("\n나이가 25세 이하인 사용자:")
for name, age in young_users.items():
    print(f'{name}: {age}세')
'''