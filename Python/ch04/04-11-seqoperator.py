# 1. 문자열 생성
sentence = "Python is a versatile programming language."

# 2. 문자열 슬라이싱을 사용하여 부분 문자열 참조
substring = sentence[7:18]
print("Substring:", substring)

# 3. 부분 문자열에 다른 문자열 추가
substring += " powerful"
print("Modified substring:", substring)

# 4. 문자열 연결
greeting = "Hello, "
name = "Alice"
message = greeting + name
print("Greeting message:", message)

# 5. 문자열 복제
stars = "*" * 10
print("Stars:", stars)

# 6. 리스트 생성
numbers = [1, 2, 3, 4, 5]

# 7. 부분 리스트에 다른 리스트 추가
subset = numbers[2:4]
subset += [6, 7]
print("Modified subset:", subset)

# 8. 리스트 연결
extended_numbers = numbers + [8, 9]
print("Extended numbers:", extended_numbers)

# 9. 리스트 반복
duplicated_numbers = numbers[:3] * 2
print("Duplicated numbers:", duplicated_numbers)

# 10. 리스트 슬라이싱을 사용하여 요소 대입
numbers[3:5] = [10, 11]
print("Updated numbers:", numbers)
