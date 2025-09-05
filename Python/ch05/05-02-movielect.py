# %% 코딩 예제 05-02movielect.py
# 1. 지정된 키와 값으로 None 생성
property = ['이름', '나이', '직업']
person_info = dict.fromkeys(property)

# 2. 항목 수정
person_info['이름'] = '앨리스'
person_info['나이'] = 30
person_info['직업'] = '소프트웨어 엔지니어'

# 3. 딕셔너리 생성자를 사용하여 딕셔너리 초기화
movie = dict(title="인셉션", director="크리스토퍼 놀란", year=2010)

# 4. 딕셔너리 항목 출력
print(movie)
print(person_info)
