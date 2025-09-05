# %% 05-09frozenset.py
# 1. 가변(set) 목록 생성
shopping_list = set(["사과", "바나나", "우유", "빵"])
print("가변 목록(set):", shopping_list)

# 2. 가변 목록에 물건 추가
shopping_list.add("치즈")
print("가변 목록(set)에 치즈 추가:", shopping_list)

# 3. 가변 목록에서 물건 제거
shopping_list.remove("우유")
print("가변 목록(set)에서 우유 제거:", shopping_list)

# 4. 불변(frozenset) 목록 생성
immutable_shopping_list = frozenset(["사과", "바나나", "우유", "빵"])
print("불변 목록(frozenset):", immutable_shopping_list)

# 불변 목록은 수정 불가능하므로 다음 줄은 오류를 발생시킵니다.
# immutable_shopping_list.add("치즈")

# 5. 불변 목록을 사용한 집합 연산
new_shopping_list = frozenset(["치즈", "물", "사과", "바나나"])
union_result = immutable_shopping_list | new_shopping_list  # 합집합
intersection_result = immutable_shopping_list & new_shopping_list  # 교집합
print("불변 목록(frozenset)을 사용한 집합 연산 - 합집합:", union_result)
print("불변 목록(frozenset)을 사용한 집합 연산 - 교집합:", intersection_result)
