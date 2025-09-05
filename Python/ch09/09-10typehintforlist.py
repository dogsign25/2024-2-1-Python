# %% 코딩 예제 09-10typehintforlist.py
# 온도 변환 프로그램
def celsius_to_fahrenheit(celsius_list: list[float]) -> list[float]:
    """
    섭씨 온도를 화씨 온도로 변환하는 함수.

    Args:
        celsius_list (List[float]): 섭씨 온도의 리스트

    Returns:
        List[float]: 화씨 온도의 리스트
    """
    fahrenheit_list = [(celsius * 9/5) + 32 for celsius in celsius_list]
    return fahrenheit_list

print("섭씨를 화씨로 변환하는 프로그램입니다.")

try:
    celsius_list = input("섭씨 온도를 입력하세요 (쉼표로 구분하여 여러 개 입력 가능): ").split(",")
    celsius_list : list[float, ...] = [float(celsius.strip()) for celsius in celsius_list]
    
    fahrenheit_list : list = celsius_to_fahrenheit(celsius_list)
    for i, celsius in enumerate(celsius_list):
        print(f"{celsius:.2f} 섭씨는 {fahrenheit_list[i]:.2f} 화씨입니다.")
        
except ValueError:
    print("유효한 숫자를 입력해주세요.")

