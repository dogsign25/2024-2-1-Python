def celsius_to_fahrenheit(celsius):
    """섭씨 온도를 화씨로 변환"""
    return (celsius * 9 / 5) + 32

def kilometers_to_miles(kilometers):
    """킬로미터를 마일로 변환"""
    return kilometers * 0.621371

def pounds_to_kilograms(pounds):
    """파운드를 킬로그램으로 변환"""
    return pounds * 0.453592

my_functions = [celsius_to_fahrenheit,kilometers_to_miles,pounds_to_kilograms]

print("다음 중 원하는 변환을 선택하시오\n"
        "1. 섭씨를 화씨로 변환\n" 
        "2. 킬로미터를 마일로 변환\n" 
        "3. 파운드를 킬로그램으로 변환")

select = int(input("번호를 입력하시오: "))
value = int(input("변환할 값을 입력하시오: "))

print(f"변환결과:{round(my_functions[select-1](value),2)}")