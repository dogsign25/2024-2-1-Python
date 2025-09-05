# 1. 문자열을 bytes로 변환
text = "Hello, World!"
# binary_data = bytes(text) # 오류 발생
binary_data = bytes(text, 'utf-8')
print(binary_data)

# 2. bytes를 문자열로 다시 변환
decoded_text = binary_data.decode('utf-8')
print(decoded_text)

# 3. 바이트 데이터 조작
data = bytearray(b'\x00\x0F\xF0\xFF')
data[2] = 0xAA
print(data)

# 4. 바이트 데이터 조작
prime_numbers = [2, 3, 5, 7]
byte_array = bytearray(prime_numbers)
print(byte_array)

