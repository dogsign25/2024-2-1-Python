# 단위 변환 함수 정의
def celsius_to_fahrenheit(celsius):
    """섭씨 온도를 화씨 온도로 변환하는 함수"""
    return (celsius * 9/5) + 32

def kilometers_to_miles(kilometers):
    """킬로미터를 마일로 변환하는 함수"""
    return kilometers * 0.621371

def pounds_to_kilograms(pounds):
    """파운드를 킬로그램으로 변환하는 함수"""
    return pounds * 0.453592

# 사용자로부터 함수 선택
print("다음 중 원하는 변환을 선택하세요:")
print("1. 섭씨를 화씨로 변환")
print("2. 킬로미터를 마일로 변환")
print("3. 파운드를 킬로그램으로 변환")

choice = int(input("\n번호를 입력하세요: "))
# 선택한 함수를 호출하여 결과 출력
if 1 <= choice <= 3:
    # 선택한 함수에서 입력 받기
    input_value = float(input("변환할 값을 입력하세요: "))
    result = 0
    if choice == 1:
        result = celsius_to_fahrenheit(input_value)
    elif choice == 2:    
        result = kilometers_to_miles(input_value)
    elif choice == 3:    
        result = pounds_to_kilograms(input_value)
    print(f"변환 결과: {result:.2f}")
else:
    print("올바른 번호를 선택하세요.")

'''
# 단위 변환 함수를 리스트에 저장
result = conversion_functions[choice - 1](input_value)
functions = [celsius_to_fahrenheit, kilometers_to_miles, pounds_to_kilograms]
'''
