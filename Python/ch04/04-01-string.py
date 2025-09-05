# 1. ASCII 코드를 사용하여 문자열을 생성
message = "Hello, Unicode!"

# 2. 문자열 출력
print(message)

# 3. 문자열의 길이 확인
length = len(message)
print(f"문자열 길이: {length} 문자")

# 4. 문자열의 첫 번째 문자 출력
first_char = message[0]
print(f"첫 번째 문자: {first_char}")

# 5. 문자 'A'의 유니 코드 값 출력
ascii_value = ord('R')
print(f'\'R\'의 유니 코드 값: {ascii_value}')

# 6. 유니 코드 값 65를 문자로 변환
char_from_unicode = chr(100)
print(f"유니 코드 100을 문자로 변환: {char_from_unicode}")
