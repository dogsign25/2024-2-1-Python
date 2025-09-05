# 1. 문자열 생성
text = "Python is a versatile programming language."

# 2. 문자열 슬라이싱을 사용하여 부분 문자열 참조
substring = text[7:18]
print("Substring:", substring)

# 3. 부분 문자열 변경
modified_text = text[:7] + "was " + text[10:]
print("Modified text:", modified_text)

# 4. 튜플 생성
colors = ("red", "green", "blue", "yellow", "purple")

# 5. 튜플 슬라이싱을 사용하여 일부 요소 참조
selected_colors = colors[1:4]
print("Selected colors:", selected_colors)

# 6. 리스트 생성
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]

# 7. 리스트 슬라이싱을 사용하여 일부 요소 참조
subset = numbers[2:7]
print("Subset of numbers:", subset)

# 8. 리스트 슬라이싱을 사용하여 요소 대입
numbers[3:6] = [11, 12, 13]
print("Updated numbers:", numbers)

# 9. 문자열 슬라이싱을 사용하여 역순 출력
reverse_text = text[::-1]
print("Reversed text:", reverse_text)

# 10. 리스트 슬라이싱과 반복을 사용하여 요소 복제
duplicated_numbers = numbers[:3] * 2
print("Duplicated numbers:", duplicated_numbers)
