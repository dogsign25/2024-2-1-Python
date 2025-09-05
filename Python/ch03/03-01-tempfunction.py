# %% 코딩 예제
# 섭씨를 화씨로 변환하는 함수 정의
def c_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit

# 화씨를 섭씨로 변환하는 함수 정의
def f_to_celsius(fahrenheit):
    celsius = (fahrenheit - 32) * 5/9
    return celsius

# 사용자로부터 섭씨 온도 입력 받기
celsius = float(input("섭씨 온도를 입력하세요: "))
# 함수 호출하여 섭씨를 화씨로 변환
fahrenheit = c_to_fahrenheit(celsius)
# 결과 출력
print(f"{celsius}도는 화씨로 {fahrenheit:.2f}도 입니다.")

# 사용자로부터 화씨 온도 입력 받기
fahrenheit = float(input("화씨 온도를 입력하세요: "))
# 함수 호출하여 화씨를 섭씨로 변환
celsius = f_to_celsius(fahrenheit)
# 결과 출력
print(f"{fahrenheit}도는 화씨로 {celsius:.2f}도 입니다.")
