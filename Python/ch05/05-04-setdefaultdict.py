# %% 코딩 예제 05-04setdefaultdict.py
# 1. 빈 사전 생성
my_dictionary = {}

# 2. setdefault() 메소드를 사용하여 값 추가
my_dictionary.setdefault("이름", "홍길동")
my_dictionary.setdefault("나이", 30)

# 3. 값 참조 및 출력
name = my_dictionary.get("이름")
age = my_dictionary.get("나이")
print(f"이름: {name}")
print(f"나이: {age}")

# 4. 값 업데이트
my_dictionary["나이"] = 31

# 5. pop() 메소드를 사용하여 항목 삭제
job = my_dictionary.pop("직업", "직업 정보 없음")
print(f"직업: {job}")

# 6. popitem() 메소드를 사용하여 마지막 항목 제거 및 반환
item = my_dictionary.popitem()
print(f"임의의 항목: {item}")

# 7. 사전 초기화 (clear() 메소드 사용)
my_dictionary.clear()
# 8. 빈 사전 확인
if not my_dictionary:
    print("빈 사전입니다.")
else:
    print("사전에 데이터가 있습니다.")
