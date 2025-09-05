# %% 코딩 예제 05-05updatedict.py
# 1. 빈 사전 생성
my_dict = {}

# 2. 사전에 항목 추가
my_dict['이름'] = '철수'
my_dict['나이'] = 20
my_dict['성별'] = '남자'

# 3. 사전 항목 업데이트
my_dict.update({'나이': 21, '직업': '학생'})

# 4. 항목 확인
if '나이' in my_dict:
    print(f'나이: {my_dict["나이"]}')
else:
    print('나이 정보가 없습니다.')

# 5. 항목 제거
if '주소' not in my_dict:
    address = my_dict.pop('주소', '주소 정보 없음')
    print(f'주소: {address}')

# 6. 마지막에 추가된 항목 제거 및 반환
random_item = my_dict.popitem()
print(f'임의 항목 제거: {random_item}')

# 7. 사전 비우기
my_dict.clear()
if not my_dict:
    print('사전이 비어 있습니다.')

# 8. 기본값 설정하여 항목 가져오기
favorite_fruit = my_dict.get('좋아하는 과일', '데이터 없음')
print(f'좋아하는 과일: {favorite_fruit}')
