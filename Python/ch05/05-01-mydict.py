# 1. 빈 사전 생성
my_dictionary = {}
# 2. 항목 추가
my_dictionary["이름"] = "홍길동"
my_dictionary["나이"] = 30
my_dictionary["직업"] = "개발자"

# 3. 사전 출력
print(my_dictionary)

# 4. 특정 항목 값 참조
name = my_dictionary["이름"]
age = my_dictionary["나이"]
job = my_dictionary["직업"]
# 5. 값을 출력
print(f"이름: {name}")
print(f"나이: {age}")
print(f"직업: {job}")

# 6. 항목 업데이트
my_dictionary["나이"] = 31
# 7. 업데이트된 값 출력
print(f"업데이트된 나이: {my_dictionary['나이']}")
