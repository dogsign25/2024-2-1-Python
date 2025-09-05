# 표준 입력으로 세 개의 실수 입력받기
input_str = input("세 개의 실수를 입력하세요 (공백으로 구분): ")
numbers = input_str.split()

# 다음 한 줄로도 가능
# numbers = input("세 개의 실수를 입력하세요 (공백으로 구분): ").split()
 
# 문자열을 실수로 변환하여 더하기
num1 = float(numbers[0])
num2 = float(numbers[1])
num3 = float(numbers[2])

# 합을 출력
result = num1 + num2 + num3
print(f"세 개의 실수의 합: {result:.2f}")
